from __future__ import annotations

import csv
import json
import os
import shutil
import sqlite3
import stat
import tempfile
import uuid
import zipfile
import zlib
from contextlib import closing, contextmanager
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path, PurePosixPath

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

from .auth import _create_session, _verify_password, get_current_user, initialise_auth_database, require_owner_admin
from .driver_safety import _SESSION_STATE as DRIVER_SESSION_STATE, initialise_driver_safety_database
from .emergency_response import confirm_expired_alerts, initialise_emergency_database
from .traffic import initialise_traffic_database


router = APIRouter(prefix="/api/v1/admin-tools", tags=["admin tools"])
MAX_BACKUP_UPLOAD_BYTES = 128 * 1024 * 1024
MAX_BACKUP_UNPACKED_BYTES = 300 * 1024 * 1024
MAX_BACKUP_DATABASE_BYTES = 64 * 1024 * 1024
MAX_BACKUP_MEMBERS = 501
REQUIRED_TABLES = {
    "users", "auth_sessions", "traffic_jobs", "traffic_candidates", "traffic_settings",
    "driver_safety_sessions", "driver_safety_events", "emergency_alerts",
    "emergency_actions", "events", "admin_settings",
}


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(value: datetime | None = None) -> str:
    return (value or _utc_now()).isoformat()


def _db_path() -> Path:
    default = Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db"
    return Path(os.getenv("ROADRAKSHAK_DB_PATH", str(default)))


def _uploads_dir() -> Path:
    custom = os.getenv("ROADRAKSHAK_TRAFFIC_UPLOAD_DIR")
    path = Path(custom) if custom else _db_path().parent / "traffic_uploads"
    return path


def _backup_dir() -> Path:
    custom = os.getenv("ROADRAKSHAK_BACKUP_DIR")
    path = Path(custom) if custom else _db_path().parent / "backups"
    path.mkdir(parents=True, exist_ok=True)
    return path


@contextmanager
def _database():
    path = _db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys=ON")
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


DEFAULT_SETTINGS = {
    "traffic_upload_retention_days": 30,
    "event_retention_days": 90,
    "backup_retention_count": 7,
    "webcam_preview_blur": False,
}


def initialise_admin_tools_database() -> None:
    with _database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS admin_settings (
                singleton_id INTEGER PRIMARY KEY CHECK(singleton_id=1),
                settings_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        connection.execute(
            "INSERT OR IGNORE INTO admin_settings(singleton_id,settings_json,updated_at) VALUES(1,?,?)",
            (json.dumps(DEFAULT_SETTINGS), _iso()),
        )


def _settings() -> dict:
    with _database() as connection:
        row = connection.execute("SELECT settings_json FROM admin_settings WHERE singleton_id=1").fetchone()
    stored = json.loads(row["settings_json"]) if row else {}
    return {**DEFAULT_SETTINGS, **stored}


class AdminSettingsUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    traffic_upload_retention_days: int = Field(ge=1, le=365)
    event_retention_days: int = Field(ge=7, le=365)
    backup_retention_count: int = Field(ge=3, le=30)
    webcam_preview_blur: bool = False


class PasswordConfirmation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    password: str = Field(min_length=1, max_length=128)


def _verify_current_admin_password(user: dict, password: str) -> None:
    with _database() as connection:
        row = connection.execute(
            "SELECT password_hash FROM users WHERE user_id=? AND role='owner_admin' AND status='active'",
            (user["user_id"],),
        ).fetchone()
    if row is None or not _verify_password(password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="Password confirmation failed")


def _rotate_backups() -> None:
    keep = int(_settings()["backup_retention_count"])
    items = sorted(
        _backup_dir().glob("road_rakshak_*.zip"),
        key=lambda item: item.stat().st_mtime,
        reverse=True,
    )
    for obsolete in items[keep:]:
        obsolete.unlink(missing_ok=True)


def _create_backup(reason: str, daily: bool = False) -> dict:
    database_path = _db_path()
    if not database_path.is_file():
        raise HTTPException(status_code=409, detail="Database file is not available yet")
    now = _utc_now()
    if daily:
        filename = f"road_rakshak_daily_{now:%Y-%m-%d}.zip"
        existing = _backup_dir() / filename
        if existing.is_file():
            return _backup_metadata(existing)
    else:
        safe_reason = "".join(ch for ch in reason.lower() if ch.isalnum() or ch in "-_")[:24] or "manual"
        filename = f"road_rakshak_{safe_reason}_{now:%Y%m%dT%H%M%SZ}_{uuid.uuid4().hex[:6]}.zip"
    target = _backup_dir() / filename
    partial = target.with_name(target.name + ".partial")

    snapshot_fd, snapshot_name = tempfile.mkstemp(prefix="rr_snapshot_", suffix=".db", dir=_backup_dir())
    os.close(snapshot_fd)
    snapshot_path = Path(snapshot_name)
    try:
        with closing(sqlite3.connect(database_path)) as source, closing(sqlite3.connect(snapshot_path)) as destination:
            source.backup(destination)
            # Sign-ins are never restored, so they are not stored in backups either.
            if destination.execute("SELECT 1 FROM sqlite_master WHERE name='auth_sessions'").fetchone():
                destination.execute("DELETE FROM auth_sessions")
                destination.commit()
                destination.execute("VACUUM")
        with zipfile.ZipFile(partial, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            archive.write(snapshot_path, arcname="road_rakshak.db")
            upload_folder = _uploads_dir()
            if upload_folder.is_dir():
                for item in upload_folder.iterdir():
                    if item.is_file() and not item.is_symlink():
                        archive.write(item, arcname=f"traffic_uploads/{item.name}")
        # Only a complete archive gets the .zip name.
        partial.replace(target)
    finally:
        snapshot_path.unlink(missing_ok=True)
        partial.unlink(missing_ok=True)
    _rotate_backups()
    return _backup_metadata(target)


def _is_restorable(path: Path) -> bool:
    """Check a backup against the limits that restore enforces."""
    try:
        if path.stat().st_size > MAX_BACKUP_UPLOAD_BYTES:
            return False
        with zipfile.ZipFile(path) as archive:
            members = archive.infolist()
    except (OSError, zipfile.BadZipFile):
        return False
    return (
        len(members) <= MAX_BACKUP_MEMBERS
        and sum(item.file_size for item in members) <= MAX_BACKUP_UNPACKED_BYTES
        and all(item.file_size <= MAX_BACKUP_DATABASE_BYTES for item in members if item.filename == "road_rakshak.db")
    )


def _backup_metadata(path: Path) -> dict:
    stat_result = path.stat()
    return {
        "filename": path.name,
        "size_bytes": stat_result.st_size,
        "restorable": _is_restorable(path),
        "created_at": datetime.fromtimestamp(stat_result.st_mtime, timezone.utc).isoformat(),
    }


def run_daily_maintenance() -> None:
    database_path = _db_path()
    if not database_path.is_file():
        return
    with _database() as connection:
        owner = connection.execute(
            "SELECT 1 FROM users WHERE role='owner_admin' AND status='active' LIMIT 1"
        ).fetchone()
    if owner is None:
        return
    try:
        _create_backup("daily", daily=True)
    except (OSError, sqlite3.Error, zipfile.BadZipFile):
        # App startup must remain available even when backup storage is full or unavailable.
        # Nothing is deleted when there is no fresh backup.
        return
    _apply_retention_policy()
    _rotate_backups()


def _apply_retention_policy() -> dict:
    settings = _settings()
    upload_cutoff = _iso(_utc_now() - timedelta(days=settings["traffic_upload_retention_days"]))
    event_cutoff = _iso(_utc_now() - timedelta(days=settings["event_retention_days"]))
    counts = {
        "traffic_jobs": 0, "traffic_candidates": 0, "driver_safety_events": 0,
        "driver_safety_sessions": 0, "emergency_alerts": 0, "emergency_actions": 0,
        "events": 0, "traffic_files": 0,
    }
    removed_files: list[Path] = []
    with _database() as connection:
        old_jobs = connection.execute(
            "SELECT job_id,stored_name FROM traffic_jobs WHERE created_at<?", (upload_cutoff,)
        ).fetchall()
        removed_files = [_uploads_dir() / Path(row["stored_name"]).name for row in old_jobs]
        old_job_ids = [row["job_id"] for row in old_jobs]
        if old_job_ids:
            placeholders = ",".join("?" for _ in old_job_ids)
            counts["traffic_candidates"] = connection.execute(
                f"DELETE FROM traffic_candidates WHERE created_at<? OR job_id IN ({placeholders})",
                (event_cutoff, *old_job_ids),
            ).rowcount
            counts["traffic_jobs"] = connection.execute(
                f"DELETE FROM traffic_jobs WHERE job_id IN ({placeholders})", old_job_ids
            ).rowcount
        else:
            counts["traffic_candidates"] = connection.execute(
                "DELETE FROM traffic_candidates WHERE created_at<?", (event_cutoff,)
            ).rowcount

        counts["driver_safety_events"] = connection.execute(
            "DELETE FROM driver_safety_events WHERE created_at<?", (event_cutoff,)
        ).rowcount
        counts["driver_safety_sessions"] = connection.execute(
            "DELETE FROM driver_safety_sessions WHERE started_at<? AND status!='active'",
            (event_cutoff,),
        ).rowcount
        old_alert_ids = [
            row["alert_id"] for row in connection.execute(
                # Alerts still waiting for a response are kept however old they are.
                "SELECT alert_id FROM emergency_alerts WHERE created_at<? AND status IN ('resolved','cancelled')",
                (event_cutoff,)
            ).fetchall()
        ]
        if old_alert_ids:
            placeholders = ",".join("?" for _ in old_alert_ids)
            counts["emergency_actions"] = connection.execute(
                f"DELETE FROM emergency_actions WHERE alert_id IN ({placeholders})", old_alert_ids
            ).rowcount
            counts["emergency_alerts"] = connection.execute(
                f"DELETE FROM emergency_alerts WHERE alert_id IN ({placeholders})", old_alert_ids
            ).rowcount
        counts["events"] = connection.execute(
            "DELETE FROM events WHERE received_at<?", (event_cutoff,)
        ).rowcount
    for path in removed_files:
        if path.is_file():
            path.unlink(missing_ok=True)
            counts["traffic_files"] += 1
    return counts


def _overview() -> dict:
    confirm_expired_alerts()
    with _database() as connection:
        user_rows = connection.execute(
            "SELECT role,status,COUNT(*) AS total FROM users GROUP BY role,status"
        ).fetchall()
        users = {"total": 0, "active": 0, "pending": 0, "owner_admin": 0, "traffic_police": 0, "driver": 0}
        for row in user_rows:
            users["total"] += row["total"]
            if row["status"] == "active":
                users["active"] += row["total"]
            if row["status"] == "pending":
                users["pending"] += row["total"]
            users[row["role"]] += row["total"]
        traffic_jobs = connection.execute("SELECT COUNT(*) FROM traffic_jobs").fetchone()[0]
        traffic_candidates = connection.execute(
            "SELECT COUNT(*) FROM traffic_candidates WHERE status='needs_review'"
        ).fetchone()[0]
        driver_events = connection.execute("SELECT COUNT(*) FROM driver_safety_events").fetchone()[0]
        driver_sessions = connection.execute(
            "SELECT COUNT(*) FROM driver_safety_sessions WHERE status='active'"
        ).fetchone()[0]
        emergency_rows = connection.execute(
            "SELECT status,COUNT(*) AS total FROM emergency_alerts GROUP BY status"
        ).fetchall()
        emergency = {key: 0 for key in ("awaiting_confirmation", "open", "dispatched", "resolved", "cancelled")}
        for row in emergency_rows:
            emergency[row["status"]] = row["total"]

        recent: list[dict] = []
        for row in connection.execute("""
            SELECT event_type AS kind,event_id AS item_id,severity,event_json AS description,
                   received_at AS created_at,'event_api' AS module
            FROM events ORDER BY received_at DESC LIMIT 12
        """).fetchall():
            try:
                decoded = json.loads(row["description"])
                description = decoded.get("event_type", row["kind"])
            except (ValueError, TypeError):
                description = row["kind"]
            recent.append({
                "module": "Event API", "record_type": "event", "id": row["item_id"],
                "status": "recorded", "severity": row["severity"], "title": description,
                "source": "event_api", "created_at": row["created_at"],
            })
        for module, table, id_column, title_column, source_column, status_column in [
            ("Traffic", "traffic_candidates", "candidate_id", "label", "source", "status"),
            ("Driver Safety", "driver_safety_events", "event_id", "label", "source", "acknowledged_at"),
            ("Emergency", "emergency_alerts", "alert_id", "title", "source", "status"),
        ]:
            for row in connection.execute(
                f"SELECT {id_column} AS item_id,{title_column} AS title,{source_column} AS source,"
                f"{status_column} AS status,severity,created_at FROM {table} ORDER BY created_at DESC LIMIT 8"
            ).fetchall():
                status = (("needs_acknowledgement" if row["status"] is None else "acknowledged") if module == "Driver Safety" else (row["status"] or "recorded"))
                recent.append({
                    "module": module, "record_type": "candidate" if module == "Traffic" else "event" if module == "Driver Safety" else "alert",
                    "id": row["item_id"], "status": status, "severity": row["severity"],
                    "title": row["title"], "source": row["source"], "created_at": row["created_at"],
                })
    recent.sort(key=lambda item: item["created_at"], reverse=True)
    return {
        "generated_at": _iso(),
        "users": users,
        "traffic": {"videos": traffic_jobs, "candidates_needing_review": traffic_candidates},
        "driver_safety": {"events": driver_events, "active_sessions": driver_sessions},
        "emergency": emergency,
        "recent_activity": recent[:12],
        "mode": "local_demo",
    }


def _csv_safe(value):
    """Stop spreadsheet programs from running user text as a formula."""
    if isinstance(value, str) and value.startswith(("=", "+", "-", "@", "\t", "\r")):
        return "'" + value
    return value


class _SafeDictWriter(csv.DictWriter):
    def writerow(self, row):
        return super().writerow({key: _csv_safe(value) for key, value in row.items()})


def _csv_export() -> str:
    confirm_expired_alerts()
    output = StringIO(newline="")
    fields = ["module", "record_type", "record_id", "status", "severity", "title", "source", "created_at", "updated_at", "details"]
    writer = _SafeDictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    with _database() as connection:
        queries = [
            ("Traffic", "video", "SELECT job_id AS record_id,status,density_level AS severity,original_name AS title,model_mode AS source,created_at,updated_at,summary_json AS details FROM traffic_jobs"),
            ("Traffic", "candidate", "SELECT candidate_id AS record_id,status,severity,label AS title,source,created_at,reviewed_at AS updated_at,notes AS details FROM traffic_candidates"),
            ("Driver Safety", "session", "SELECT session_id AS record_id,status,'info' AS severity,'Driver Safety session' AS title,'local_webcam' AS source,started_at AS created_at,ended_at AS updated_at,'' AS details FROM driver_safety_sessions"),
            ("Driver Safety", "event", "SELECT event_id AS record_id,CASE WHEN acknowledged_at IS NULL THEN 'needs_review' ELSE 'acknowledged' END AS status,severity,label AS title,source,created_at,acknowledged_at AS updated_at,payload_json AS details FROM driver_safety_events"),
            ("Emergency", "alert", "SELECT alert_id AS record_id,status,severity,title,source,created_at,COALESCE(resolved_at,cancelled_at,dispatched_at) AS updated_at,details || ' | ' || zone || ' | ' || destination AS details FROM emergency_alerts"),
        ]
        for module, record_type, sql in queries:
            for row in connection.execute(sql).fetchall():
                writer.writerow({"module": module, "record_type": record_type, **dict(row)})
        for row in connection.execute(
            "SELECT event_id,event_type,severity,observed_at,received_at,event_json FROM events ORDER BY received_at"
        ).fetchall():
            try:
                payload = json.loads(row["event_json"])
            except (ValueError, TypeError):
                payload = {}
            writer.writerow({
                "module": "Event API", "record_type": "event", "record_id": row["event_id"],
                "status": "recorded", "severity": row["severity"], "title": row["event_type"],
                "source": payload.get("device_id", "event_api"), "created_at": row["observed_at"],
                "updated_at": row["received_at"], "details": json.dumps(payload.get("payload", {}), ensure_ascii=False),
            })
        for row in connection.execute(
            "SELECT action_id AS record_id,action AS title,note AS details,created_at,actor_user_id AS source,alert_id FROM emergency_actions"
        ).fetchall():
            writer.writerow({
                "module": "Emergency", "record_type": "action", "record_id": row["record_id"],
                "status": "recorded", "title": row["title"], "source": "Police/Admin action",
                "created_at": row["created_at"], "details": row["details"] + " | alert " + row["alert_id"],
            })
    return output.getvalue()


def _validate_backup_archive(archive_path: Path, staging_dir: Path) -> tuple[Path, Path]:
    staged_db = staging_dir / "road_rakshak.db"
    staged_uploads = staging_dir / "traffic_uploads"
    staged_uploads.mkdir(parents=True, exist_ok=True)
    total_size = 0
    found_database = False
    try:
        with zipfile.ZipFile(archive_path, "r") as archive:
            members = archive.infolist()
            if len(members) > MAX_BACKUP_MEMBERS:
                raise HTTPException(status_code=413, detail="Backup contains too many files")
            for info in members:
                name = info.filename
                pure = PurePosixPath(name)
                if pure.is_absolute() or ".." in pure.parts or "\\" in name or ":" in name:
                    raise HTTPException(status_code=400, detail="Backup archive contains an unsafe path")
                file_mode = (info.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(file_mode):
                    raise HTTPException(status_code=400, detail="Backup archive cannot contain symbolic links")
                if info.is_dir():
                    continue
                total_size += info.file_size
                if total_size > MAX_BACKUP_UNPACKED_BYTES:
                    raise HTTPException(status_code=413, detail="Backup expands beyond the allowed size")
                if name == "road_rakshak.db":
                    target = staged_db
                    found_database = True
                    if info.file_size > MAX_BACKUP_DATABASE_BYTES:
                        raise HTTPException(status_code=413, detail="Database in backup is too large")
                elif len(pure.parts) == 2 and pure.parts[0] == "traffic_uploads":
                    target = staged_uploads / pure.parts[1]
                    if target.name != pure.parts[1] or not target.name:
                        raise HTTPException(status_code=400, detail="Backup contains an unsafe media filename")
                else:
                    raise HTTPException(status_code=400, detail="Backup archive contains an unexpected file")
                with archive.open(info, "r") as source, target.open("wb") as destination:
                    shutil.copyfileobj(source, destination, length=1024 * 1024)
    except (zipfile.BadZipFile, zlib.error, EOFError, RuntimeError, NotImplementedError) as exc:
        # Damaged, password-protected or unsupported compression.
        raise HTTPException(status_code=400, detail="Uploaded backup is not a valid ZIP archive") from exc
    if not found_database or not staged_db.is_file():
        raise HTTPException(status_code=400, detail="Backup archive does not contain road_rakshak.db")
    return staged_db, staged_uploads


def _preserve_current_admin_password(path: Path, user: dict) -> None:
    """Carry the current live Owner Admin password hash into an older backup."""
    with _database() as connection:
        live_admin = connection.execute(
            "SELECT password_hash FROM users WHERE user_id=? AND role='owner_admin' AND status='active'",
            (user["user_id"],),
        ).fetchone()
    if live_admin is None:
        raise HTTPException(status_code=403, detail="Current Owner Admin account is no longer active")
    try:
        with closing(sqlite3.connect(path)) as connection:
            cursor = connection.execute(
                "UPDATE users SET password_hash=? WHERE user_id=? AND role='owner_admin' AND status='active'",
                (live_admin["password_hash"], user["user_id"]),
            )
            if cursor.rowcount != 1:
                raise HTTPException(status_code=403, detail="Backup Owner Admin identity could not be preserved")
            connection.commit()
    except sqlite3.DatabaseError as exc:
        raise HTTPException(status_code=400, detail="Could not preserve the current Owner Admin credential in the backup") from exc


def _validate_database_snapshot(path: Path, user: dict) -> None:
    try:
        with closing(sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)) as connection:
            check = connection.execute("PRAGMA integrity_check").fetchone()[0]
            if check != "ok":
                raise HTTPException(status_code=400, detail="Backup database failed its integrity check")
            tables = {
                row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
            }
            if not REQUIRED_TABLES.issubset(tables):
                raise HTTPException(status_code=400, detail="Backup database is missing required Road Rakshak tables")
            backup_admin = connection.execute(
                "SELECT user_id FROM users WHERE user_id=? AND role='owner_admin' AND status='active'",
                (user["user_id"],),
            ).fetchone()
            if backup_admin is None:
                raise HTTPException(status_code=403, detail="Backup does not belong to the currently signed-in Owner Admin identity")
    except sqlite3.DatabaseError as exc:
        raise HTTPException(status_code=400, detail="Backup database could not be opened") from exc


def _refuse_while_processing() -> None:
    with _database() as connection:
        busy = connection.execute("SELECT 1 FROM traffic_jobs WHERE status='processing' LIMIT 1").fetchone()
    if busy:
        raise HTTPException(status_code=409, detail="A traffic video is still processing. Try again when it finishes.")


@router.get("/overview")
def get_overview(_: dict = Depends(require_owner_admin)) -> dict:
    return _overview()


@router.get("/export.csv")
def export_csv(_: dict = Depends(require_owner_admin)) -> Response:
    content = "\ufeff" + _csv_export()  # BOM so Excel reads Hindi and dashes correctly
    filename = f"road_rakshak_report_{_utc_now():%Y%m%dT%H%M%SZ}.csv"
    return Response(
        content=content,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/privacy-settings")
def get_privacy_settings(_: dict = Depends(get_current_user)) -> dict:
    # Only the non-sensitive preview preference is exposed to authenticated users.
    return {"webcam_preview_blur": bool(_settings()["webcam_preview_blur"])}


@router.get("/settings")
def get_admin_settings(_: dict = Depends(require_owner_admin)) -> dict:
    return _settings()


@router.put("/settings")
def update_admin_settings(data: AdminSettingsUpdate, _: dict = Depends(require_owner_admin)) -> dict:
    values = data.model_dump()
    current = _settings()
    # A shorter retention period deletes records at once, so keep a copy first.
    if any(values[key] < current[key] for key in ("traffic_upload_retention_days", "event_retention_days")):
        _create_backup("pre_settings")
    with _database() as connection:
        connection.execute(
            "UPDATE admin_settings SET settings_json=?,updated_at=? WHERE singleton_id=1",
            (json.dumps(values), _iso()),
        )
    retention = _apply_retention_policy()
    _rotate_backups()
    return {"settings": values, "retention_applied": retention}


@router.post("/maintenance/run")
def run_maintenance(_: dict = Depends(require_owner_admin)) -> dict:
    backup = _create_backup("pre_maintenance")
    retention = _apply_retention_policy()
    _rotate_backups()
    return {"message": "Backup created and retention policy applied.", "backup": backup, "retention": retention}


@router.get("/backups")
def list_backups(_: dict = Depends(require_owner_admin)) -> dict:
    items = sorted(_backup_dir().glob("road_rakshak_*.zip"), key=lambda path: path.stat().st_mtime, reverse=True)
    return {"count": len(items), "items": [_backup_metadata(path) for path in items]}


@router.post("/backups")
def create_backup(_: dict = Depends(require_owner_admin)) -> dict:
    backup = _create_backup("manual")
    return {"message": "Database and traffic-upload backup created.", "backup": backup}


@router.get("/backups/{filename}")
def download_backup(filename: str, _: dict = Depends(require_owner_admin)):
    if Path(filename).name != filename or not filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Invalid backup filename")
    path = _backup_dir() / filename
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Backup file not found")
    return FileResponse(path, media_type="application/zip", filename=filename)


@router.post("/backups/restore")
async def restore_backup(
    response: Response,
    file: UploadFile = File(...),
    password: str = Form(..., min_length=1, max_length=128),
    user: dict = Depends(require_owner_admin),
) -> dict:
    if Path(file.filename or "").suffix.lower() != ".zip":
        raise HTTPException(status_code=415, detail="Upload a Road Rakshak .zip backup")
    _verify_current_admin_password(user, password)
    _refuse_while_processing()
    archive_fd, archive_name = tempfile.mkstemp(prefix="rr_restore_", suffix=".zip", dir=_backup_dir())
    os.close(archive_fd)
    archive_path = Path(archive_name)
    staging_dir = Path(tempfile.mkdtemp(prefix="rr_restore_stage_", dir=_backup_dir()))
    staged_old_uploads = _backup_dir() / ("restore_previous_uploads_" + uuid.uuid4().hex)
    moved_old_uploads = False
    moved_new_uploads = False
    try:
        total = 0
        with archive_path.open("wb") as output:
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_BACKUP_UPLOAD_BYTES:
                    raise HTTPException(status_code=413, detail="Backup archive upload exceeds 128 MB")
                output.write(chunk)
        staged_db, staged_uploads = _validate_backup_archive(archive_path, staging_dir)
        _validate_database_snapshot(staged_db, user)
        _preserve_current_admin_password(staged_db, user)
        safety_backup = _create_backup("pre_restore")

        uploads_target = _uploads_dir()
        uploads_target.parent.mkdir(parents=True, exist_ok=True)
        if uploads_target.exists():
            shutil.move(str(uploads_target), str(staged_old_uploads))
            moved_old_uploads = True
        shutil.move(str(staged_uploads), str(uploads_target))
        moved_new_uploads = True

        try:
            with closing(sqlite3.connect(staged_db)) as source, closing(sqlite3.connect(_db_path())) as destination:
                # A backup must not bring back sign-ins that were since logged out.
                source.execute("DELETE FROM auth_sessions")
                source.commit()
                source.backup(destination)
            initialise_auth_database()
        except Exception:
            if moved_new_uploads and uploads_target.exists():
                shutil.rmtree(uploads_target, ignore_errors=True)
            if moved_old_uploads and staged_old_uploads.exists():
                shutil.move(str(staged_old_uploads), str(uploads_target))
            raise

        if staged_old_uploads.exists():
            shutil.rmtree(staged_old_uploads, ignore_errors=True)
        DRIVER_SESSION_STATE.clear()
        # Upgrade an older backup's tables and close work that cannot resume.
        initialise_traffic_database()
        initialise_driver_safety_database()
        initialise_emergency_database()
        initialise_admin_tools_database()
        _create_session(response, user["user_id"])
        return {
            "message": "Backup restored successfully. Your Owner Admin session has been renewed.",
            "safety_backup": safety_backup,
            "restored_traffic_files": sum(1 for item in uploads_target.iterdir() if item.is_file()),
        }
    finally:
        await file.close()
        archive_path.unlink(missing_ok=True)
        shutil.rmtree(staging_dir, ignore_errors=True)
        if staged_old_uploads.exists() and moved_new_uploads:
            shutil.rmtree(staged_old_uploads, ignore_errors=True)


@router.post("/reset-demo-data")
def reset_demo_data(data: PasswordConfirmation, user: dict = Depends(require_owner_admin)) -> dict:
    _verify_current_admin_password(user, data.password)
    _refuse_while_processing()
    safety_backup = _create_backup("pre_reset")
    counts: dict[str, int] = {}
    with _database() as connection:
        for table in ("emergency_actions", "emergency_alerts", "driver_safety_events",
                      "driver_safety_sessions", "traffic_candidates", "traffic_jobs", "events"):
            counts[table] = connection.execute(f"DELETE FROM {table}").rowcount
    upload_folder = _uploads_dir()
    files_removed = 0
    if upload_folder.is_dir():
        for item in upload_folder.iterdir():
            if item.is_file() and not item.is_symlink():
                item.unlink(missing_ok=True)
                files_removed += 1
    counts["traffic_files"] = files_removed
    DRIVER_SESSION_STATE.clear()
    return {
        "message": "Demo data cleared. User accounts, authentication sessions, module settings and backups were preserved.",
        "deleted": counts,
        "safety_backup": safety_backup,
    }
