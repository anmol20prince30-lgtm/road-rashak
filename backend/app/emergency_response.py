from __future__ import annotations

import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field

from .auth import get_current_user

router = APIRouter(prefix="/api/v1/emergency", tags=["emergency response"])
_CONFIRM_WINDOW_SECONDS = 10
_DRIVER_ROLES = {"driver", "owner_admin"}
_POLICE_ROLES = {"traffic_police", "owner_admin"}
_ACTIVE_STATUSES = "('awaiting_confirmation','open','dispatched')"

# Fictional coordinates and route values for the offline hackathon demonstration.
# No real GPS, hospital, ambulance or public-safety service is connected.
DEMO_ZONES = {
    "ZONE-A": {"destination": "Demo City Hospital", "distance_km": 2.4, "eta_minutes": 6},
    "ZONE-B": {"destination": "Demo City Hospital", "distance_km": 3.1, "eta_minutes": 8},
    "ZONE-C": {"destination": "Demo City Hospital", "distance_km": 1.8, "eta_minutes": 5},
}


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(value: datetime | None = None) -> str:
    return (value or _utc_now()).isoformat()


def _parse_datetime(value: str) -> datetime:
    return datetime.fromisoformat(value)


@contextmanager
def _database(write: bool = False):
    """Use write=True for check-then-change work, so two requests cannot both pass the check."""
    path = Path(os.getenv("ROADRAKSHAK_DB_PATH", str(Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db")))
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        if write:
            connection.execute("BEGIN IMMEDIATE")
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialise_emergency_database() -> None:
    with _database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS emergency_alerts (
                alert_id TEXT PRIMARY KEY,
                reporter_user_id TEXT NOT NULL,
                source TEXT NOT NULL,
                status TEXT NOT NULL,
                severity TEXT NOT NULL,
                title TEXT NOT NULL,
                details TEXT NOT NULL,
                zone TEXT NOT NULL,
                destination TEXT NOT NULL,
                route_distance_km REAL NOT NULL,
                eta_minutes INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                confirmation_deadline TEXT,
                confirmed_at TEXT,
                dispatched_at TEXT,
                resolved_at TEXT,
                cancelled_at TEXT,
                dispatched_by TEXT,
                resolved_by TEXT,
                cancelled_by TEXT
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS emergency_actions (
                action_id TEXT PRIMARY KEY,
                alert_id TEXT NOT NULL,
                actor_user_id TEXT NOT NULL,
                action TEXT NOT NULL,
                note TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(alert_id) REFERENCES emergency_alerts(alert_id)
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_emergency_alerts_status ON emergency_alerts(status,created_at)")
        connection.execute("CREATE INDEX IF NOT EXISTS idx_emergency_alerts_reporter ON emergency_alerts(reporter_user_id,created_at)")
        connection.execute("CREATE INDEX IF NOT EXISTS idx_emergency_actions_alert ON emergency_actions(alert_id,created_at)")


def _require_driver_or_admin(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] not in _DRIVER_ROLES:
        raise HTTPException(status_code=403, detail="Only Driver and Owner Admin accounts can raise a demo SOS")
    return user


def _require_police_or_admin(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] not in _POLICE_ROLES:
        raise HTTPException(status_code=403, detail="Traffic Police or Owner Admin access required")
    return user


def _add_action(connection: sqlite3.Connection, alert_id: str, actor_user_id: str, action: str, note: str = "") -> None:
    connection.execute("""
        INSERT INTO emergency_actions(action_id,alert_id,actor_user_id,action,note,created_at)
        VALUES(?,?,?,?,?,?)
    """, (str(uuid.uuid4()), alert_id, actor_user_id, action, note[:300], _iso()))


def _auto_confirm_expired(connection: sqlite3.Connection) -> int:
    now = _utc_now()
    rows = connection.execute("""
        SELECT alert_id,reporter_user_id FROM emergency_alerts
        WHERE status='awaiting_confirmation' AND confirmation_deadline<=?
    """, (_iso(now),)).fetchall()
    for row in rows:
        updated = connection.execute("""
            UPDATE emergency_alerts SET status='open',confirmed_at=?
            WHERE alert_id=? AND status='awaiting_confirmation'
        """, (_iso(now), row["alert_id"]))
        if updated.rowcount != 1:
            continue  # another request confirmed it first
        _add_action(
            connection, row["alert_id"], row["reporter_user_id"], "impact_auto_confirmed",
            "10-second demo cancellation window expired without cancellation.",
        )
    return len(rows)


def _alert(connection: sqlite3.Connection, row: sqlite3.Row, include_history: bool = True) -> dict:
    item = {
        "alert_id": row["alert_id"],
        "source": row["source"],
        "status": row["status"],
        "severity": row["severity"],
        "title": row["title"],
        "details": row["details"],
        "zone": row["zone"],
        "destination": row["destination"],
        "route_distance_km": row["route_distance_km"],
        "eta_minutes": row["eta_minutes"],
        "created_at": row["created_at"],
        "confirmation_deadline": row["confirmation_deadline"],
        "confirmed_at": row["confirmed_at"],
        "dispatched_at": row["dispatched_at"],
        "resolved_at": row["resolved_at"],
        "cancelled_at": row["cancelled_at"],
    }
    if include_history:
        actions = connection.execute("""
            SELECT action,note,created_at FROM emergency_actions
            WHERE alert_id=? ORDER BY created_at,action_id
        """, (row["alert_id"],)).fetchall()
        item["history"] = [
            {"action": a["action"], "note": a["note"], "created_at": a["created_at"]}
            for a in actions
        ]
    return item


def confirm_expired_alerts() -> None:
    """Apply the cancellation timeout before admin statistics or exports are read."""
    with _database() as connection:
        _auto_confirm_expired(connection)


def _fetch_owned_alert(alert_id: str, user: dict, police_view: bool = False) -> sqlite3.Row:
    with _database() as connection:
        _auto_confirm_expired(connection)
        if police_view and user["role"] in _POLICE_ROLES:
            row = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        else:
            row = connection.execute(
                "SELECT * FROM emergency_alerts WHERE alert_id=? AND reporter_user_id=?",
                (alert_id, user["user_id"]),
            ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Emergency alert not found")
    return row


class ImpactSimulationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    zone: Literal["ZONE-A", "ZONE-B", "ZONE-C"] = "ZONE-A"


class ManualSosRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    zone: Literal["ZONE-A", "ZONE-B", "ZONE-C"] = "ZONE-A"


class ResolveRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    note: str = Field(default="Resolved in the offline demo.", max_length=300)


def _create_alert(user: dict, source: str, zone: str, pending: bool) -> tuple[dict, bool]:
    """Return (alert, duplicate). One active alert per reporter and source."""
    route = DEMO_ZONES[zone]
    alert_id = str(uuid.uuid4())
    now = _utc_now()
    deadline = now + timedelta(seconds=_CONFIRM_WINDOW_SECONDS) if pending else None
    title = "Simulated impact alert" if pending else "Manual SOS alert"
    details = (
        "A simulated impact event needs driver confirmation. Cancel within 10 seconds if this is a false alarm."
        if pending else
        "Driver manually raised an SOS in the Road Rakshak offline demonstration."
    )
    status = "awaiting_confirmation" if pending else "open"
    severity = "high" if pending else "critical"
    with _database(write=True) as connection:
        _auto_confirm_expired(connection)
        existing = connection.execute(
            "SELECT * FROM emergency_alerts WHERE reporter_user_id=? AND source=? "
            f"AND status IN {_ACTIVE_STATUSES} ORDER BY created_at DESC LIMIT 1",
            (user["user_id"], source),
        ).fetchone()
        if existing is not None:
            return _alert(connection, existing), True
        connection.execute("""
            INSERT INTO emergency_alerts(
                alert_id,reporter_user_id,source,status,severity,title,details,zone,
                destination,route_distance_km,eta_minutes,created_at,confirmation_deadline
            ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            alert_id, user["user_id"], source, status, severity, title, details, zone,
            route["destination"], route["distance_km"], route["eta_minutes"],
            _iso(now), _iso(deadline) if deadline else None,
        ))
        _add_action(connection, alert_id, user["user_id"],
                    "manual_sos_raised" if not pending else "impact_simulated",
                    "All location and response values are fictional demo data.")
        row = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        return _alert(connection, row), False


@router.post("/alerts/manual-sos", status_code=201)
def raise_manual_sos(response: Response, data: ManualSosRequest | None = None,
                     user: dict = Depends(_require_driver_or_admin)) -> dict:
    alert, duplicate = _create_alert(user, "manual_sos", data.zone if data else "ZONE-A", pending=False)
    if duplicate:
        response.status_code = 200
    message = ("Your manual SOS is already active. No second alert was created." if duplicate
               else "Manual SOS added to the simulated Police response queue.")
    return {"message": message, "alert": alert, "duplicate": duplicate, "is_simulated": True}


@router.post("/alerts/impact-simulation", status_code=201)
def simulate_impact(data: ImpactSimulationRequest, response: Response,
                    user: dict = Depends(_require_driver_or_admin)) -> dict:
    alert, duplicate = _create_alert(user, "impact_simulation", data.zone, pending=True)
    if duplicate:
        response.status_code = 200
    message = ("A simulated impact alert is already active. No second alert was created." if duplicate
               else "Simulated impact created. The 10-second cancellation window is now active.")
    return {
        "message": message,
        "alert": alert,
        "duplicate": duplicate,
        "cancel_window_seconds": _CONFIRM_WINDOW_SECONDS,
        "is_simulated": True,
    }


@router.get("/alerts")
def list_alerts(limit: int = 50, user: dict = Depends(get_current_user)) -> dict:
    safe_limit = max(1, min(limit, 100))
    with _database() as connection:
        _auto_confirm_expired(connection)
        if user["role"] in _POLICE_ROLES:
            rows = connection.execute(
                "SELECT * FROM emergency_alerts "
                f"ORDER BY status IN {_ACTIVE_STATUSES} DESC, created_at DESC LIMIT ?", (safe_limit,)
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM emergency_alerts WHERE reporter_user_id=? "
                f"ORDER BY status IN {_ACTIVE_STATUSES} DESC, created_at DESC LIMIT ?",
                (user["user_id"], safe_limit),
            ).fetchall()
        return {"count": len(rows), "items": [_alert(connection, row) for row in rows],
                "map_mode": "fictional_offline_demo"}


@router.post("/alerts/{alert_id}/confirm")
def confirm_impact(alert_id: str, user: dict = Depends(_require_driver_or_admin)) -> dict:
    with _database(write=True) as connection:
        row = connection.execute(
            "SELECT * FROM emergency_alerts WHERE alert_id=? AND reporter_user_id=?",
            (alert_id, user["user_id"]),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Emergency alert not found")
        if row["source"] != "impact_simulation" or row["status"] != "awaiting_confirmation":
            raise HTTPException(status_code=409, detail="This impact alert is not awaiting confirmation")
        if _utc_now() < _parse_datetime(row["confirmation_deadline"]):
            raise HTTPException(status_code=409, detail="Wait for the full 10-second cancellation window or cancel the demo alert")
        now = _iso()
        connection.execute(
            "UPDATE emergency_alerts SET status='open',confirmed_at=? WHERE alert_id=?",
            (now, alert_id),
        )
        _add_action(connection, alert_id, user["user_id"], "impact_confirmed",
                    "Driver confirmed the simulated impact after the cancellation window.")
        updated = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        return {"message": "Simulated impact confirmed and sent to the Police response queue.", "alert": _alert(connection, updated)}


@router.post("/alerts/{alert_id}/cancel")
def cancel_alert(alert_id: str, user: dict = Depends(get_current_user)) -> dict:
    is_police = user["role"] in _POLICE_ROLES
    if user["role"] not in _DRIVER_ROLES | _POLICE_ROLES:
        raise HTTPException(status_code=403, detail="Emergency alert cancellation is not available for this role")
    with _database(write=True) as connection:
        _auto_confirm_expired(connection)
        if is_police:
            row = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        else:
            row = connection.execute(
                "SELECT * FROM emergency_alerts WHERE alert_id=? AND reporter_user_id=?",
                (alert_id, user["user_id"]),
            ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Emergency alert not found")
        if row["status"] not in {"awaiting_confirmation", "open", "dispatched"}:
            raise HTTPException(status_code=409, detail="This alert can no longer be cancelled")
        if not is_police and row["status"] != "awaiting_confirmation":
            raise HTTPException(status_code=403, detail="Drivers can only cancel their impact alert during the 10-second window")
        now = _iso()
        connection.execute(
            "UPDATE emergency_alerts SET status='cancelled',cancelled_at=?,cancelled_by=? WHERE alert_id=?",
            (now, user["user_id"], alert_id),
        )
        _add_action(connection, alert_id, user["user_id"], "alert_cancelled",
                    "Alert cancelled by " + ("Police/Admin" if is_police else "reporting Driver") + ".")
        updated = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        return {"message": "Emergency demo alert cancelled.", "alert": _alert(connection, updated)}


@router.post("/alerts/{alert_id}/dispatch")
def dispatch_alert(alert_id: str, user: dict = Depends(_require_police_or_admin)) -> dict:
    with _database(write=True) as connection:
        _auto_confirm_expired(connection)
        row = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Emergency alert not found")
        if row["status"] != "open":
            raise HTTPException(status_code=409, detail="Only open, confirmed alerts can be dispatched")
        now = _iso()
        connection.execute(
            "UPDATE emergency_alerts SET status='dispatched',dispatched_at=?,dispatched_by=? WHERE alert_id=?",
            (now, user["user_id"], alert_id),
        )
        _add_action(connection, alert_id, user["user_id"], "ambulance_dispatched",
                    "Simulated ambulance route started on the fictional offline map.")
        updated = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        return {"message": "Simulated ambulance dispatched on the demo route.", "alert": _alert(connection, updated)}


@router.post("/alerts/{alert_id}/resolve")
def resolve_alert(alert_id: str, data: ResolveRequest, user: dict = Depends(_require_police_or_admin)) -> dict:
    with _database(write=True) as connection:
        row = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Emergency alert not found")
        if row["status"] not in {"open", "dispatched"}:
            raise HTTPException(status_code=409, detail="Only open or dispatched alerts can be resolved")
        now = _iso()
        connection.execute(
            "UPDATE emergency_alerts SET status='resolved',resolved_at=?,resolved_by=? WHERE alert_id=?",
            (now, user["user_id"], alert_id),
        )
        _add_action(connection, alert_id, user["user_id"], "alert_resolved", data.note.strip())
        updated = connection.execute("SELECT * FROM emergency_alerts WHERE alert_id=?", (alert_id,)).fetchone()
        return {"message": "Demo alert marked resolved.", "alert": _alert(connection, updated)}
