from __future__ import annotations

import json
import os
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal
from uuid import UUID

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

from .admin_tools import initialise_admin_tools_database, router as admin_tools_router, run_daily_maintenance
from .auth import get_current_user, initialise_auth_database, require_owner_admin, router as auth_router
from .driver_safety import initialise_driver_safety_database, router as driver_safety_router
from .emergency_response import initialise_emergency_database, router as emergency_router
from .traffic import initialise_traffic_database, router as traffic_router


DEFAULT_DB_PATH = Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db"


def get_db_path() -> Path:
    return Path(os.getenv("ROADRAKSHAK_DB_PATH", str(DEFAULT_DB_PATH)))


@contextmanager
def database():
    path = get_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def initialise_database() -> None:
    with database() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                event_id TEXT PRIMARY KEY,
                event_type TEXT NOT NULL,
                module TEXT NOT NULL,
                device_id TEXT NOT NULL,
                observed_at TEXT NOT NULL,
                received_at TEXT NOT NULL,
                severity TEXT NOT NULL,
                confidence REAL NOT NULL,
                event_json TEXT NOT NULL
            )
            """
        )
        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_events_received ON events(received_at)"
        )
        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_events_type ON events(event_type)"
        )


class Location(BaseModel):
    model_config = ConfigDict(extra="forbid")
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    accuracy_m: float | None = Field(default=None, ge=0)
    heading_deg: float | None = Field(default=None, ge=0, le=360)
    speed_kph: float | None = Field(default=None, ge=0)


class EvidenceRef(BaseModel):
    model_config = ConfigDict(extra="allow")
    type: str
    object_key: str | None = None
    sha256: str | None = None


class ModelInfo(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str
    version: str


class IntegrityInfo(BaseModel):
    model_config = ConfigDict(extra="allow")
    key_id: str | None = None
    signature: str | None = None


class RoadEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    schema_version: Literal["1.0"] = "1.0"
    event_id: UUID
    event_type: str = Field(min_length=3, max_length=100)
    module: str = Field(min_length=2, max_length=60)
    device_id: str = Field(min_length=2, max_length=100)
    tenant_id: str | None = None
    observed_at: datetime
    sequence: int | None = Field(default=None, ge=0)
    location: Location | None = None
    confidence: float = Field(ge=0, le=1)
    severity: Literal["info", "low", "medium", "high", "critical"]
    model: ModelInfo | None = None
    evidence: list[EvidenceRef] = Field(default_factory=list)
    offline_generated: bool = False
    payload: dict[str, Any] = Field(default_factory=dict)
    integrity: IntegrityInfo | None = None


def require_event_reader(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] not in {"owner_admin", "traffic_police"}:
        raise HTTPException(status_code=403, detail="Owner Admin or Police access required")
    return user


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialise_database()
    initialise_auth_database()
    initialise_traffic_database()
    initialise_driver_safety_database()
    initialise_emergency_database()
    initialise_admin_tools_database()
    run_daily_maintenance()
    yield


app = FastAPI(
    title="Road Rakshak API",
    version="0.1.0",
    description=(
        "Development event-ingestion API. Demo only; not approved for real "
        "enforcement, emergency dispatch or production use."
    ),
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(traffic_router)
app.include_router(driver_safety_router)
app.include_router(emergency_router)
app.include_router(admin_tools_router)


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "road-rakshak-api", "version": "0.1.0"}


@app.post("/api/v1/events", status_code=202)
def ingest_event(
    event: RoadEvent, _: dict = Depends(require_owner_admin)
) -> dict[str, Any]:
    event_json = event.model_dump(mode="json")
    received_at = datetime.now(timezone.utc).isoformat()
    try:
        with database() as connection:
            cursor = connection.execute(
                """
                INSERT OR IGNORE INTO events (
                    event_id, event_type, module, device_id, observed_at,
                    received_at, severity, confidence, event_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(event.event_id),
                    event.event_type,
                    event.module,
                    event.device_id,
                    event.observed_at.isoformat(),
                    received_at,
                    event.severity,
                    event.confidence,
                    json.dumps(event_json, separators=(",", ":")),
                ),
            )
            inserted = cursor.rowcount == 1
    except sqlite3.Error as exc:
        raise HTTPException(status_code=500, detail="Event storage failed") from exc

    return {
        "event_id": str(event.event_id),
        "status": "accepted" if inserted else "duplicate",
        "received_at": received_at,
    }


@app.get("/api/v1/events")
def list_events(
    limit: int = Query(default=50, ge=1, le=200),
    event_type: str | None = Query(default=None, max_length=100),
    _: dict = Depends(require_event_reader),
) -> dict[str, Any]:
    with database() as connection:
        if event_type:
            rows = connection.execute(
                "SELECT event_json FROM events WHERE event_type = ? "
                "ORDER BY received_at DESC LIMIT ?",
                (event_type, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT event_json FROM events ORDER BY received_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
    return {"count": len(rows), "items": [json.loads(row["event_json"]) for row in rows]}


@app.get("/api/v1/events/{event_id}")
def get_event(
    event_id: UUID, _: dict = Depends(require_event_reader)
) -> dict[str, Any]:
    with database() as connection:
        row = connection.execute(
            "SELECT event_json FROM events WHERE event_id = ?", (str(event_id),)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return json.loads(row["event_json"])

# Serve the self-contained frontend from the same local origin as the API.
DASHBOARD_DIR = Path(__file__).resolve().parents[2] / "dashboard"
if DASHBOARD_DIR.is_dir():
    app.mount("/", StaticFiles(directory=str(DASHBOARD_DIR), html=True), name="dashboard")
