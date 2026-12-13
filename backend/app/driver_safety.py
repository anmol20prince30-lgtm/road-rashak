from __future__ import annotations

import json
import os
import sqlite3
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

import cv2
import numpy as np
from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from pydantic import BaseModel, ConfigDict

from .auth import get_current_user

router = APIRouter(prefix="/api/v1/driver-safety", tags=["driver safety"])
MAX_FRAME_BYTES = 1024 * 1024
ALLOWED_ROLES = {"driver", "owner_admin"}
# The dashboard sends 320 px frames. The cap stops a small, highly compressed
# upload from expanding into hundreds of megabytes when it is decoded.
MAX_FRAME_PIXELS = 1920 * 1080
# A longer pause than this between frames means nothing was observed, so it
# must not count as continuous "face missing" or "eyes missing" time.
MAX_FRAME_GAP_SECONDS = 3.0
_SESSION_STATE: dict[str, dict] = {}
_FACE_CASCADE = cv2.CascadeClassifier(str(Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"))
_EYE_CASCADE = cv2.CascadeClassifier(str(Path(cv2.data.haarcascades) / "haarcascade_eye_tree_eyeglasses.xml"))


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def _database():
    path = Path(os.getenv("ROADRAKSHAK_DB_PATH", str(Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db")))
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialise_driver_safety_database() -> None:
    with _database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS driver_safety_sessions (
                session_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                status TEXT NOT NULL,
                calibrated INTEGER NOT NULL DEFAULT 0,
                baseline_x REAL,
                baseline_y REAL,
                started_at TEXT NOT NULL,
                ended_at TEXT
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS driver_safety_events (
                event_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                session_id TEXT,
                event_type TEXT NOT NULL,
                severity TEXT NOT NULL,
                label TEXT NOT NULL,
                source TEXT NOT NULL,
                created_at TEXT NOT NULL,
                acknowledged_at TEXT,
                payload_json TEXT NOT NULL
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_driver_events_user_created ON driver_safety_events(user_id,created_at)")
        # Calibration lives in memory, so sessions from a previous run cannot resume.
        connection.execute(
            "UPDATE driver_safety_sessions SET status='stopped',ended_at=? WHERE status='active'", (_now(),)
        )


def _require_driver_workspace(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] not in ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Driver Safety is available to Driver and Owner Admin accounts")
    return user


def _owned_session(session_id: str, user: dict) -> sqlite3.Row:
    with _database() as connection:
        row = connection.execute(
            "SELECT * FROM driver_safety_sessions WHERE session_id=? AND user_id=?",
            (session_id, user["user_id"]),
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Driver Safety session not found")
    return row


def _image_size(raw: bytes) -> tuple[int, int] | None:
    """Read width and height from a PNG or JPEG header without decoding pixels."""
    if raw.startswith(b"\x89PNG\r\n\x1a\n") and len(raw) >= 24:
        return int.from_bytes(raw[16:20], "big"), int.from_bytes(raw[20:24], "big")
    if not raw.startswith(b"\xff\xd8"):
        return None
    position = 2
    while position + 9 < len(raw):
        if raw[position] != 0xFF:
            return None
        marker = raw[position + 1]
        if marker == 0xFF:  # fill byte
            position += 1
            continue
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:  # markers without a length
            position += 2
            continue
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(raw[position + 7:position + 9], "big"), int.from_bytes(raw[position + 5:position + 7], "big")
        position += 2 + int.from_bytes(raw[position + 2:position + 4], "big")
    return None


def _decode_frame(raw: bytes) -> np.ndarray:
    if not raw:
        raise HTTPException(status_code=400, detail="Camera frame is empty")
    size = _image_size(raw)
    if size is None:
        raise HTTPException(status_code=400, detail="Camera frame is not a valid JPEG or PNG image")
    if size[0] * size[1] > MAX_FRAME_PIXELS:
        raise HTTPException(status_code=413, detail="Camera frame resolution is too large")
    frame = cv2.imdecode(np.frombuffer(raw, dtype=np.uint8), cv2.IMREAD_COLOR)
    if frame is None:
        raise HTTPException(status_code=400, detail="Camera frame is not a valid JPEG or PNG image")
    height, width = frame.shape[:2]
    if width < 80 or height < 60:
        raise HTTPException(status_code=400, detail="Camera frame is too small")
    if max(width, height) > 640:
        scale = 640 / max(width, height)
        frame = cv2.resize(frame, (int(width * scale), int(height * scale)))
    return frame


def _detect_face_and_eyes(frame: np.ndarray) -> tuple[tuple[int, int, int, int] | None, int, int, int]:
    if _FACE_CASCADE.empty() or _EYE_CASCADE.empty():
        raise HTTPException(status_code=503, detail="OpenCV face/eye cascade files are unavailable")
    gray = cv2.equalizeHist(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
    faces = _FACE_CASCADE.detectMultiScale(gray, scaleFactor=1.12, minNeighbors=5, minSize=(40, 40))
    if len(faces) == 0:
        return None, 0, frame.shape[1], frame.shape[0]
    if len(faces) > 1:
        # Ambiguous frame: never guess that the largest visible face is the driver.
        return None, 0, frame.shape[1], frame.shape[0]
    face = faces[0]
    x, y, width, height = [int(value) for value in face]
    upper_face = gray[y:y + max(1, int(height * 0.62)), x:x + width]
    eyes = _EYE_CASCADE.detectMultiScale(upper_face, scaleFactor=1.1, minNeighbors=4, minSize=(10, 10))
    return (x, y, width, height), len(eyes), frame.shape[1], frame.shape[0]


def _insert_event(user_id: str, session_id: str | None, event_type: str, severity: str,
                  label: str, source: str, payload: dict | None = None) -> dict:
    event = {
        "event_id": str(uuid.uuid4()), "session_id": session_id, "event_type": event_type,
        "severity": severity, "label": label, "source": source, "created_at": _now(),
        "acknowledged": False, "payload": payload or {},
    }
    with _database() as connection:
        connection.execute("""
            INSERT INTO driver_safety_events(
                event_id,user_id,session_id,event_type,severity,label,source,
                created_at,acknowledged_at,payload_json
            ) VALUES(?,?,?,?,?,?,?,?,?,?)
        """, (event["event_id"], user_id, session_id, event_type, severity, label,
              source, event["created_at"], None, json.dumps(event["payload"], separators=(",", ":"))))
    return event


def _event(row: sqlite3.Row) -> dict:
    return {
        "event_id": row["event_id"], "session_id": row["session_id"],
        "event_type": row["event_type"], "severity": row["severity"],
        "label": row["label"], "source": row["source"], "created_at": row["created_at"],
        "acknowledged": row["acknowledged_at"] is not None,
        "payload": json.loads(row["payload_json"]),
    }


class AlcoholDemoRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    level: Literal["clear", "warning", "critical"]


@router.post("/sessions", status_code=201)
def start_session(user: dict = Depends(_require_driver_workspace)) -> dict:
    session_id, started_at = str(uuid.uuid4()), _now()
    with _database() as connection:
        # One camera session per user: close any left open by a closed tab.
        stale = [row["session_id"] for row in connection.execute(
            "SELECT session_id FROM driver_safety_sessions WHERE user_id=? AND status='active'", (user["user_id"],)
        )]
        connection.execute(
            "UPDATE driver_safety_sessions SET status='stopped',ended_at=? WHERE user_id=? AND status='active'",
            (started_at, user["user_id"]),
        )
        for old_session_id in stale:
            _SESSION_STATE.pop(old_session_id, None)
        connection.execute(
            "INSERT INTO driver_safety_sessions(session_id,user_id,status,calibrated,started_at) VALUES(?,?, 'active', 0, ?)",
            (session_id, user["user_id"], started_at),
        )
    _SESSION_STATE[session_id] = {
        "calibrated": False, "baseline": None, "face_missing_since": None,
        "eyes_missing_since": None, "off_center_since": None, "last_event": {},
    }
    return {"session_id": session_id, "status": "active", "calibrated": False,
            "started_at": started_at, "message": "Session created. Start the webcam, sit centred and complete calibration."}


@router.post("/sessions/{session_id}/calibrate")
async def calibrate_session(session_id: str, frame: UploadFile = File(...),
                            user: dict = Depends(_require_driver_workspace)) -> dict:
    row = _owned_session(session_id, user)
    if row["status"] != "active":
        raise HTTPException(status_code=409, detail="This Driver Safety session is not active")

    # A new calibration attempt invalidates any previous baseline immediately.
    # If this attempt fails, monitoring cannot continue with stale calibration.
    _SESSION_STATE[session_id] = {
        "calibrated": False, "baseline": None, "face_missing_since": None,
        "eyes_missing_since": None, "off_center_since": None, "last_event": {},
    }
    with _database() as connection:
        connection.execute(
            "UPDATE driver_safety_sessions SET calibrated=0,baseline_x=NULL,baseline_y=NULL "
            "WHERE session_id=? AND user_id=?",
            (session_id, user["user_id"]),
        )

    raw = await frame.read(MAX_FRAME_BYTES + 1)
    await frame.close()
    if len(raw) > MAX_FRAME_BYTES:
        raise HTTPException(status_code=413, detail="Camera frame exceeds the 1 MB limit")
    image = _decode_frame(raw)
    face, eyes_count, frame_width, frame_height = _detect_face_and_eyes(image)
    if face is None:
        raise HTTPException(status_code=422, detail="No single face detected. Ensure only the driver is in frame, improve lighting and try again.")
    if eyes_count < 1:
        raise HTTPException(
            status_code=422,
            detail="Eyes not detected. Improve lighting, remove obstructions and look toward the camera before calibrating.",
        )
    x, y, width, height = face
    baseline_x, baseline_y = (x + width / 2) / frame_width, (y + height / 2) / frame_height
    _SESSION_STATE[session_id] = {
        "calibrated": True, "baseline": (baseline_x, baseline_y), "face_missing_since": None,
        "eyes_missing_since": None, "off_center_since": None, "last_event": {},
    }
    with _database() as connection:
        connection.execute(
            "UPDATE driver_safety_sessions SET calibrated=1,baseline_x=?,baseline_y=? WHERE session_id=? AND user_id=?",
            (baseline_x, baseline_y, session_id, user["user_id"]),
        )
    return {"session_id": session_id, "calibrated": True, "face_present": True,
            "eyes_visible": eyes_count >= 1, "message": "Calibration saved for this session. Keep the same camera position."}


@router.post("/sessions/{session_id}/frame")
async def process_camera_frame(session_id: str, frame: UploadFile = File(...),
                               user: dict = Depends(_require_driver_workspace)) -> dict:
    row = _owned_session(session_id, user)
    if row["status"] != "active":
        raise HTTPException(status_code=409, detail="This Driver Safety session is not active")
    state = _SESSION_STATE.get(session_id)
    if not state or not state.get("calibrated"):
        raise HTTPException(status_code=409, detail="Calibrate the camera before monitoring")
    raw = await frame.read(MAX_FRAME_BYTES + 1)
    await frame.close()
    if len(raw) > MAX_FRAME_BYTES:
        raise HTTPException(status_code=413, detail="Camera frame exceeds the 1 MB limit")
    image = _decode_frame(raw)
    face, eyes_count, frame_width, frame_height = _detect_face_and_eyes(image)
    now = time.monotonic()
    cues: list[str] = []
    new_events: list[dict] = []
    last_frame_at = state.get("last_frame_at")
    if last_frame_at is not None and now - last_frame_at > MAX_FRAME_GAP_SECONDS:
        state["face_missing_since"] = state["eyes_missing_since"] = state["off_center_since"] = None
    state["last_frame_at"] = now

    def maybe_event(event_type: str, severity: str, label: str, cue: str) -> None:
        # Keyed by severity too, so an escalation to "high" is not swallowed
        # by the cooldown of the earlier "medium" event.
        key = f"{event_type}:{severity}"
        previous = state["last_event"].get(key)
        if previous is not None and now - previous < 20.0:
            return
        state["last_event"][key] = now
        new_events.append(_insert_event(user["user_id"], session_id, event_type, severity,
                                        label, "experimental_haar_cascade"))
        cues.append(cue)

    if face is None:
        if state["face_missing_since"] is None:
            state["face_missing_since"] = now
        state["eyes_missing_since"] = None
        state["off_center_since"] = None
        missing_for = now - state["face_missing_since"]
        if missing_for >= 2.0:
            maybe_event("face_not_visible", "medium",
                        "Face not visible — monitoring paused until the face returns.",
                        "face_not_visible")
        status = "face_not_visible"
        message = "No single face is available (face missing or multiple faces detected). Monitoring cues are paused."
        monitoring_active = False
        alert_level = "medium" if missing_for >= 2.0 else "normal"
        face_offset = None
    else:
        state["face_missing_since"] = None
        x, y, width, height = face
        centre_x, centre_y = (x + width / 2) / frame_width, (y + height / 2) / frame_height
        baseline_x, baseline_y = state["baseline"]
        face_offset = round(float(((centre_x - baseline_x) ** 2 + (centre_y - baseline_y) ** 2) ** 0.5), 3)
        monitoring_active = True

        if eyes_count < 1:
            if state["eyes_missing_since"] is None:
                state["eyes_missing_since"] = now
            eyes_missing_for = now - state["eyes_missing_since"]
            if eyes_missing_for >= 2.5:
                severity = "high" if eyes_missing_for >= 5.0 else "medium"
                maybe_event("eye_visibility_loss", severity,
                            "Eyes not detected continuously — possible fatigue cue, not a drowsiness diagnosis.",
                            "possible_fatigue")
        else:
            state["eyes_missing_since"] = None
            cues.append("eyes_visible")

        if face_offset >= 0.20:
            if state["off_center_since"] is None:
                state["off_center_since"] = now
            if now - state["off_center_since"] >= 1.8:
                maybe_event("attention_shift", "medium",
                            "Face moved away from the calibration centre — possible attention shift, not gaze tracking.",
                            "possible_attention_shift")
        else:
            state["off_center_since"] = None

        fatigue_seconds = now - state["eyes_missing_since"] if state["eyes_missing_since"] is not None else 0.0
        if fatigue_seconds >= 5.0:
            alert_level, status = "high", "possible_fatigue"
            message = "Eyes are not being detected. Take a safe break and verify the camera view."
        elif face_offset >= 0.20 and state["off_center_since"] is not None and now - state["off_center_since"] >= 1.8:
            alert_level, status = "medium", "possible_attention_shift"
            message = "Face position shifted from calibration. This is only a rough attention cue."
        elif eyes_count < 1:
            alert_level = "medium" if fatigue_seconds >= 2.5 else "normal"
            status = "eyes_not_detected"
            message = "Eyes are not clearly visible. Lighting, glasses or head angle may affect this result."
        else:
            alert_level, status = "normal", "monitoring"
            message = "Face and eye regions are visible."

    return {
        "session_id": session_id, "status": status, "alert_level": alert_level,
        "face_present": face is not None, "eyes_visible": bool(face is not None and eyes_count >= 1),
        "monitoring_active": monitoring_active, "face_offset_from_calibration": face_offset,
        "cues": list(dict.fromkeys(cues)), "new_events": new_events, "message": message,
        "processed_at": _now(),
        "privacy": "Frame decoded in memory and discarded; no webcam image is stored.",
    }


@router.post("/sessions/{session_id}/stop")
def stop_session(session_id: str, user: dict = Depends(_require_driver_workspace)) -> dict:
    _owned_session(session_id, user)
    ended_at = _now()
    with _database() as connection:
        connection.execute(
            "UPDATE driver_safety_sessions SET status='stopped',ended_at=? WHERE session_id=? AND user_id=? AND status='active'",
            (ended_at, session_id, user["user_id"]),
        )
    _SESSION_STATE.pop(session_id, None)
    return {"session_id": session_id, "status": "stopped", "ended_at": ended_at}


@router.get("/events")
def list_events(
    limit: int = Query(default=40, ge=1, le=200),
    offset: int = Query(default=0, ge=0, le=100000),
    user: dict = Depends(_require_driver_workspace),
) -> dict:
    with _database() as connection:
        rows = connection.execute(
            """
            SELECT * FROM driver_safety_events
            WHERE user_id=?
            ORDER BY CASE WHEN acknowledged_at IS NULL THEN 0 ELSE 1 END ASC,
                     created_at DESC
            LIMIT ? OFFSET ?
            """,
            (user["user_id"], limit, offset),
        ).fetchall()
        total = connection.execute(
            "SELECT COUNT(*) FROM driver_safety_events WHERE user_id=?",
            (user["user_id"],),
        ).fetchone()[0]
        pending = connection.execute(
            "SELECT COUNT(*) FROM driver_safety_events WHERE user_id=? AND acknowledged_at IS NULL",
            (user["user_id"],),
        ).fetchone()[0]
    next_offset = offset + len(rows)
    return {
        "count": len(rows), "total": total, "pending_count": pending,
        "items": [_event(row) for row in rows],
        "has_more": next_offset < total, "next_offset": next_offset,
    }


@router.post("/events/{event_id}/acknowledge")
def acknowledge_event(event_id: str, user: dict = Depends(_require_driver_workspace)) -> dict:
    with _database() as connection:
        cursor = connection.execute(
            "UPDATE driver_safety_events SET acknowledged_at=? WHERE event_id=? AND user_id=? AND acknowledged_at IS NULL",
            (_now(), event_id, user["user_id"]),
        )
        if cursor.rowcount != 1:
            exists = connection.execute(
                "SELECT 1 FROM driver_safety_events WHERE event_id=? AND user_id=?",
                (event_id, user["user_id"]),
            ).fetchone()
            if exists is None:
                raise HTTPException(status_code=404, detail="Driver Safety event not found")
        row = connection.execute(
            "SELECT * FROM driver_safety_events WHERE event_id=? AND user_id=?",
            (event_id, user["user_id"]),
        ).fetchone()
    return {"message": "Event acknowledged", "event": _event(row)}


@router.post("/alcohol-demo", status_code=201)
def create_alcohol_demo(data: AlcoholDemoRequest, user: dict = Depends(_require_driver_workspace)) -> dict:
    labels = {
        "clear": ("Alcohol status — SIMULATED: clear demo state", "info"),
        "warning": ("Alcohol status — SIMULATED: warning demo state", "medium"),
        "critical": ("Alcohol status — SIMULATED: critical demo state", "high"),
    }
    label, severity = labels[data.level]
    event = _insert_event(
        user["user_id"], None, "alcohol_status_demo", severity, label,
        "simulated_demo_only", {"level": data.level, "real_sensor_connected": False},
    )
    return {
        "message": "Simulated alcohol-status event created. No alcohol sensor or breath measurement is connected.",
        "event": event, "is_simulated": True,
    }
