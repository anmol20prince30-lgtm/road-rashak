from __future__ import annotations

import json
import mimetypes
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

import cv2
import numpy as np
from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field, model_validator

from .auth import get_current_user


router = APIRouter(prefix="/api/v1/traffic", tags=["traffic monitoring"])
MAX_UPLOAD_BYTES = 40 * 1024 * 1024
ALLOWED_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
SAMPLE_INTERVAL_MS = 500
MAX_SAMPLED_FRAMES = 180
COCO_LABELS = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck",
    "boat", "traffic light", "fire hydrant", "stop sign", "parking meter", "bench",
    "bird", "cat", "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra",
    "giraffe", "backpack", "umbrella", "handbag", "tie", "suitcase", "frisbee",
    "skis", "snowboard", "sports ball", "kite", "baseball bat", "baseball glove",
    "skateboard", "surfboard", "tennis racket", "bottle", "wine glass", "cup",
    "fork", "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange",
    "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair", "couch",
    "potted plant", "bed", "dining table", "toilet", "tv", "laptop", "mouse",
    "remote", "keyboard", "cell phone", "microwave", "oven", "toaster", "sink",
    "refrigerator", "book", "clock", "vase", "scissors", "teddy bear", "hair drier",
    "toothbrush",
]
VEHICLE_LABELS = {"car", "motorcycle", "bus", "truck", "bicycle"}
CUSTOM_LABELS = {"helmet", "no_helmet", "triple_riding"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _db_path() -> Path:
    default = Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db"
    return Path(os.getenv("ROADRAKSHAK_DB_PATH", str(default)))


def _upload_dir() -> Path:
    custom = os.getenv("ROADRAKSHAK_TRAFFIC_UPLOAD_DIR")
    path = Path(custom) if custom else _db_path().parent / "traffic_uploads"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _connect() -> sqlite3.Connection:
    path = _db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


@contextmanager
def _database():
    connection = _connect()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialise_traffic_database() -> None:
    with _database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS traffic_jobs (
                job_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                original_name TEXT NOT NULL,
                stored_name TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                duration_seconds REAL,
                width INTEGER,
                height INTEGER,
                fps REAL,
                status TEXT NOT NULL,
                model_mode TEXT,
                moving_objects INTEGER NOT NULL DEFAULT 0,
                vehicle_count INTEGER,
                density_level TEXT,
                summary_json TEXT,
                error_message TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS traffic_candidates (
                candidate_id TEXT PRIMARY KEY,
                job_id TEXT,
                event_type TEXT NOT NULL,
                label TEXT NOT NULL,
                severity TEXT NOT NULL,
                confidence REAL,
                source TEXT NOT NULL,
                status TEXT NOT NULL,
                bbox_json TEXT,
                notes TEXT,
                created_at TEXT NOT NULL,
                reviewed_at TEXT,
                reviewed_by TEXT,
                FOREIGN KEY(job_id) REFERENCES traffic_jobs(job_id)
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_traffic_jobs_created ON traffic_jobs(created_at)")
        # Processing runs inside this server process, so a job still marked "processing"
        # at startup was interrupted and would otherwise stay locked forever.
        connection.execute(
            "UPDATE traffic_jobs SET status='failed',error_message=?,updated_at=? WHERE status='processing'",
            ("Processing was interrupted. Press Process to run it again.", _now()),
        )
        connection.execute("CREATE INDEX IF NOT EXISTS idx_traffic_candidates_status ON traffic_candidates(status,created_at)")
        connection.execute("""
            CREATE TABLE IF NOT EXISTS traffic_settings (
                singleton_id INTEGER PRIMARY KEY CHECK(singleton_id=1),
                settings_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        defaults = {
            "lane_direction": "left_to_right",
            "density_medium_threshold": 3,
            "density_high_threshold": 7,
            "min_motion_area": 420,
            "sample_interval_ms": SAMPLE_INTERVAL_MS,
        }
        connection.execute(
            "INSERT OR IGNORE INTO traffic_settings(singleton_id,settings_json,updated_at) VALUES(1,?,?)",
            (json.dumps(defaults), _now()),
        )


def _require_traffic_user(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] not in {"owner_admin", "traffic_police"}:
        raise HTTPException(status_code=403, detail="Traffic Monitoring is available to Owner Admin and Traffic Police accounts")
    return user


def _job(row: sqlite3.Row) -> dict:
    summary = json.loads(row["summary_json"]) if row["summary_json"] else None
    return {
        "job_id": row["job_id"],
        "original_name": row["original_name"],
        "file_size": row["file_size"],
        "duration_seconds": row["duration_seconds"],
        "width": row["width"],
        "height": row["height"],
        "fps": row["fps"],
        "status": row["status"],
        "model_mode": row["model_mode"],
        "moving_objects": row["moving_objects"],
        "vehicle_count": row["vehicle_count"],
        "density_level": row["density_level"],
        "summary": summary,
        "error_message": row["error_message"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def _candidate(row: sqlite3.Row) -> dict:
    return {
        "candidate_id": row["candidate_id"],
        "job_id": row["job_id"],
        "event_type": row["event_type"],
        "label": row["label"],
        "severity": row["severity"],
        "confidence": row["confidence"],
        "source": row["source"],
        "status": row["status"],
        "bbox": json.loads(row["bbox_json"]) if row["bbox_json"] else None,
        "notes": row["notes"],
        "created_at": row["created_at"],
        "reviewed_at": row["reviewed_at"],
    }


def _settings() -> dict:
    with _database() as connection:
        row = connection.execute(
            "SELECT settings_json FROM traffic_settings WHERE singleton_id=1"
        ).fetchone()
    if row is None:
        initialise_traffic_database()
        return _settings()
    return json.loads(row["settings_json"])


class TrafficSettingsUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    lane_direction: Literal["left_to_right", "right_to_left", "top_to_bottom", "bottom_to_top"]
    density_medium_threshold: int = Field(ge=1, le=100)
    density_high_threshold: int = Field(ge=2, le=150)
    min_motion_area: int = Field(ge=100, le=20000)
    sample_interval_ms: int = Field(ge=250, le=3000)

    @model_validator(mode="after")
    def validate_density_thresholds(self):
        if self.density_high_threshold <= self.density_medium_threshold:
            raise ValueError("High density threshold must be greater than medium threshold")
        return self


class ReviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Literal["approved", "rejected"]
    notes: str = Field(default="", max_length=500)


class DemoScenarioRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    scenario: Literal["helmet_violation", "triple_riding", "wrong_way", "high_density"]


def _model_path() -> Path:
    configured = os.getenv("ROADRAKSHAK_TRAFFIC_MODEL")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parents[2] / "models" / "traffic.onnx"


def _model_labels() -> list[str]:
    configured = os.getenv("ROADRAKSHAK_TRAFFIC_LABELS", "")
    if configured.strip():
        return [label.strip().lower() for label in configured.split(",") if label.strip()]
    return COCO_LABELS


def _load_onnx_detector():
    path = _model_path()
    if not path.is_file():
        return None, None
    try:
        net = cv2.dnn.readNetFromONNX(str(path))
        net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
        net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)
        return net, _model_labels()
    except Exception:
        return None, None


def _onnx_detections(frame: np.ndarray, net, labels: list[str]) -> list[dict]:
    height, width = frame.shape[:2]
    size = 640
    blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (size, size), swapRB=True, crop=False)
    net.setInput(blob)
    output = np.asarray(net.forward())
    output = np.squeeze(output)
    if output.ndim != 2:
        return []
    if output.shape[0] < output.shape[1]:
        output = output.T

    boxes = []
    scores = []
    class_ids = []
    for row in output:
        if len(row) < 5:
            continue
        if len(row) == 85:
            objectness = float(row[4])
            class_scores = row[5:]
            class_id = int(np.argmax(class_scores))
            confidence = objectness * float(class_scores[class_id])
        else:
            class_scores = row[4:]
            class_id = int(np.argmax(class_scores))
            confidence = float(class_scores[class_id])
        if confidence < 0.35 or class_id >= len(labels):
            continue
        label = labels[class_id]
        if label not in VEHICLE_LABELS | {"person"} | CUSTOM_LABELS:
            continue
        cx, cy, box_w, box_h = [float(value) for value in row[:4]]
        if max(abs(cx), abs(cy), abs(box_w), abs(box_h)) <= 2:
            cx *= size
            cy *= size
            box_w *= size
            box_h *= size
        x1 = int(max(0, (cx - box_w / 2) * width / size))
        y1 = int(max(0, (cy - box_h / 2) * height / size))
        x2 = int(min(width, (cx + box_w / 2) * width / size))
        y2 = int(min(height, (cy + box_h / 2) * height / size))
        if x2 <= x1 or y2 <= y1:
            continue
        boxes.append([x1, y1, x2 - x1, y2 - y1])
        scores.append(confidence)
        class_ids.append(class_id)

    indices = cv2.dnn.NMSBoxes(boxes, scores, 0.35, 0.45)
    detections = []
    for index in np.asarray(indices).reshape(-1) if len(indices) else []:
        x, y, box_w, box_h = boxes[int(index)]
        class_id = class_ids[int(index)]
        detections.append({
            "label": labels[class_id],
            "confidence": round(float(scores[int(index)]), 3),
            "bbox": [int(x), int(y), int(x + box_w), int(y + box_h)],
            "source": "onnx_model",
        })
    return detections


def _motion_detections(frame: np.ndarray, subtractor, min_area: int) -> list[dict]:
    mask = subtractor.apply(frame)
    _, mask = cv2.threshold(mask, 200, 255, cv2.THRESH_BINARY)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    height, width = frame.shape[:2]
    detections = []
    for contour in sorted(contours, key=cv2.contourArea, reverse=True)[:12]:
        area = cv2.contourArea(contour)
        if area < min_area:
            continue
        x, y, box_w, box_h = cv2.boundingRect(contour)
        if box_w < 12 or box_h < 10 or box_w > width * 0.9 or box_h > height * 0.9:
            continue
        aspect = box_w / max(1, box_h)
        if aspect < 0.35 or aspect > 5.0:
            continue
        detections.append({
            "label": "moving_object",
            "confidence": None,
            "bbox": [int(x), int(y), int(x + box_w), int(y + box_h)],
            "source": "opencv_motion_fallback",
        })
    return detections


def _density_level(peak_count: int, settings: dict) -> str:
    if peak_count >= settings["density_high_threshold"]:
        return "high"
    if peak_count >= settings["density_medium_threshold"]:
        return "medium"
    return "low"


def _insert_candidate(
    connection: sqlite3.Connection,
    job_id: str | None,
    event_type: str,
    label: str,
    severity: str,
    confidence: float | None,
    source: str,
    status: str = "needs_review",
    bbox: list[int] | None = None,
) -> str:
    candidate_id = str(uuid.uuid4())
    connection.execute("""
        INSERT INTO traffic_candidates(
            candidate_id,job_id,event_type,label,severity,confidence,source,status,bbox_json,created_at
        ) VALUES(?,?,?,?,?,?,?,?,?,?)
    """, (
        candidate_id, job_id, event_type, label, severity, confidence, source, status,
        json.dumps(bbox) if bbox else None, _now(),
    ))
    return candidate_id


def _direction_is_wrong(start: tuple[int, int], end: tuple[int, int], direction: str) -> bool:
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    if direction == "left_to_right":
        return dx < -24
    if direction == "right_to_left":
        return dx > 24
    if direction == "top_to_bottom":
        return dy < -24
    return dy > 24


def _process_job(job_id: str, stored_name: str) -> None:
    video_path = _upload_dir() / stored_name
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        with _database() as connection:
            connection.execute(
                "UPDATE traffic_jobs SET status='failed',error_message=?,updated_at=? WHERE job_id=?",
                ("Video could not be opened. Try a standard MP4/H.264 clip.", _now(), job_id),
            )
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    duration = round(frame_count / fps, 2) if fps > 0 else None
    settings = _settings()
    net, labels = _load_onnx_detector()
    mode = "onnx_cpu" if net is not None else "opencv_motion_fallback"
    subtractor = cv2.createBackgroundSubtractorMOG2(history=90, varThreshold=35, detectShadows=False)

    frame_step = max(1, int((fps or 15) * settings["sample_interval_ms"] / 1000))
    sampled = 0
    total_detections = 0
    vehicle_detections = 0
    peak_objects = 0
    per_frame_counts = []
    tracks: list[dict] = []
    wrong_way_reported = set()
    custom_event_counts = {"helmet_violation": 0, "triple_riding": 0}
    processing_error = None

    try:
        frame_index = 0
        while sampled < MAX_SAMPLED_FRAMES:
            ok, frame = cap.read()
            if not ok:
                break
            if frame_index % frame_step == 0:
                if max(width, height) > 960:
                    scale = 960 / max(width, height)
                    frame = cv2.resize(frame, (int(width * scale), int(height * scale)))
                if net is not None and labels is not None:
                    detections = _onnx_detections(frame, net, labels)
                else:
                    detections = _motion_detections(frame, subtractor, settings["min_motion_area"])
                sampled += 1
                total_detections += len(detections)
                current_vehicles = [d for d in detections if d["label"] in VEHICLE_LABELS]
                vehicle_detections += len(current_vehicles)
                count_for_density = len(current_vehicles) if net is not None else len(detections)
                peak_objects = max(peak_objects, count_for_density)
                per_frame_counts.append(count_for_density)

                for detection in detections:
                    label = detection["label"]
                    if label == "no_helmet":
                        custom_event_counts["helmet_violation"] += 1
                    elif label == "triple_riding":
                        custom_event_counts["triple_riding"] += 1

                if net is not None:
                    direction = settings["lane_direction"]
                    for detection in current_vehicles:
                        x1, y1, x2, y2 = detection["bbox"]
                        center = ((x1 + x2) // 2, (y1 + y2) // 2)
                        best = None
                        best_distance = 10_000
                        for track in tracks:
                            if track["label"] != detection["label"]:
                                continue
                            distance = float(np.hypot(center[0] - track["last"][0], center[1] - track["last"][1]))
                            if distance < best_distance:
                                best = track
                                best_distance = distance
                        if best is not None and best_distance < max(55, width * 0.16):
                            best["last"] = center
                            best["seen"] += 1
                            if best["seen"] >= 3 and not best["reported"]:
                                if _direction_is_wrong(best["first"], center, direction):
                                    wrong_way_reported.add(best["track_id"])
                                    best["reported"] = True
                                    with _database() as connection:
                                        _insert_candidate(
                                            connection, job_id, "wrong_way_candidate",
                                            "Wrong-way movement candidate — human review required",
                                            "high", 0.62, "onnx_model_plus_lane_rule",
                                            bbox=detection["bbox"],
                                        )
                        else:
                            tracks.append({
                                "track_id": str(uuid.uuid4()),
                                "label": detection["label"],
                                "first": center,
                                "last": center,
                                "seen": 1,
                                "reported": False,
                            })
                elif sampled <= 2:
                    # Let the background model learn the static road before interpreting motion.
                    pass
            frame_index += 1
    except Exception as exc:
        processing_error = str(exc)
    finally:
        cap.release()

    if processing_error:
        with _database() as connection:
            connection.execute(
                "UPDATE traffic_jobs SET status='failed',error_message=?,updated_at=? WHERE job_id=?",
                (f"Processing failed: {processing_error[:220]}", _now(), job_id),
            )
        return

    mean_objects = round(float(np.mean(per_frame_counts)), 2) if per_frame_counts else 0
    density = _density_level(peak_objects, settings)
    custom_candidates = 0
    if net is not None and labels is not None:
        for event_type, count in custom_event_counts.items():
            if count:
                for _ in range(min(count, 5)):
                    with _database() as connection:
                        _insert_candidate(
                            connection, job_id, event_type,
                            "Specialist model candidate — human review required",
                            "medium", 0.55, "custom_onnx_class",
                        )
                    custom_candidates += 1

    summary = {
        "sampled_frames": sampled,
        "sample_interval_ms": settings["sample_interval_ms"],
        "mean_objects_per_sample": mean_objects,
        "peak_objects_per_sample": peak_objects,
        "wrong_way_candidates": len(wrong_way_reported),
        "specialist_model_candidates": custom_candidates,
        "lane_direction": settings["lane_direction"],
        "density_method": "vehicle detections" if net is not None else "motion-object estimate",
        "detection_disclaimer": (
            "ONNX detections are model candidates and need human review."
            if net is not None else
            "OpenCV background subtraction finds moving regions only; it does not identify vehicles, helmets or riders."
        ),
    }
    with _database() as connection:
        connection.execute("""
            UPDATE traffic_jobs
            SET status='completed',duration_seconds=?,width=?,height=?,fps=?,model_mode=?,
                moving_objects=?,vehicle_count=?,density_level=?,summary_json=?,updated_at=?
            WHERE job_id=?
        """, (
            duration, width, height, fps, mode, total_detections,
            len(tracks) if net is not None else None,
            density, json.dumps(summary), _now(), job_id,
        ))


@router.get("/model-status")
def model_status(_: dict = Depends(_require_traffic_user)) -> dict:
    path = _model_path()
    net, labels = _load_onnx_detector()
    if net is None:
        return {
            "mode": "opencv_motion_fallback",
            "semantic_model_available": False,
            "model_name": None,
            "message": "No compatible ONNX traffic model found. Only moving regions can be estimated; vehicles and violations are not semantically identified.",
            "supported_custom_labels": sorted(CUSTOM_LABELS),
        }
    return {
        "mode": "onnx_cpu",
        "semantic_model_available": True,
        "model_name": path.name,
        "message": "Local ONNX model loaded on CPU. Outputs are candidates and need human review.",
        "supported_custom_labels": [label for label in labels if label in CUSTOM_LABELS],
    }


@router.get("/settings")
def get_settings(_: dict = Depends(_require_traffic_user)) -> dict:
    return _settings()


@router.put("/settings")
def update_settings(data: TrafficSettingsUpdate, _: dict = Depends(_require_traffic_user)) -> dict:
    values = data.model_dump()
    with _database() as connection:
        connection.execute(
            "UPDATE traffic_settings SET settings_json=?,updated_at=? WHERE singleton_id=1",
            (json.dumps(values), _now()),
        )
    return values


@router.post("/videos", status_code=201)
async def upload_video(file: UploadFile = File(...), user: dict = Depends(_require_traffic_user)) -> dict:
    original_name = Path(file.filename or "traffic-video.mp4").name[:180]
    extension = Path(original_name).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail="Supported formats: MP4, MOV, AVI, MKV and WebM")
    job_id = str(uuid.uuid4())
    stored_name = f"{job_id}{extension}"
    destination = _upload_dir() / stored_name
    total = 0
    try:
        with destination.open("wb") as output:
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_UPLOAD_BYTES:
                    raise HTTPException(status_code=413, detail="Maximum video upload size is 40 MB")
                output.write(chunk)
    except Exception:
        destination.unlink(missing_ok=True)
        raise
    finally:
        await file.close()
    if total < 128:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail="The uploaded file is empty or too small to be a valid video")
    now = _now()
    with _database() as connection:
        connection.execute("""
            INSERT INTO traffic_jobs(job_id,user_id,original_name,stored_name,file_size,status,created_at,updated_at)
            VALUES(?,?,?,?,?,'uploaded',?,?)
        """, (job_id, user["user_id"], original_name, stored_name, total, now, now))
        row = connection.execute("SELECT * FROM traffic_jobs WHERE job_id=?", (job_id,)).fetchone()
    return _job(row)


@router.get("/videos")
def list_videos(_: dict = Depends(_require_traffic_user)) -> dict:
    with _database() as connection:
        rows = connection.execute(
            "SELECT * FROM traffic_jobs ORDER BY created_at DESC LIMIT 50"
        ).fetchall()
    return {"count": len(rows), "items": [_job(row) for row in rows]}


@router.get("/videos/{job_id}")
def get_video_job(job_id: str, _: dict = Depends(_require_traffic_user)) -> dict:
    with _database() as connection:
        row = connection.execute("SELECT * FROM traffic_jobs WHERE job_id=?", (job_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Traffic video job not found")
    return _job(row)


@router.get("/videos/{job_id}/file")
def get_video_file(job_id: str, _: dict = Depends(_require_traffic_user)):
    with _database() as connection:
        row = connection.execute(
            "SELECT stored_name,original_name FROM traffic_jobs WHERE job_id=?", (job_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Traffic video job not found")
    path = _upload_dir() / row["stored_name"]
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Video file is no longer available")
    media_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return FileResponse(path, media_type=media_type, filename=row["original_name"], content_disposition_type="inline")


@router.post("/videos/{job_id}/process", status_code=202)
def start_processing(job_id: str, background_tasks: BackgroundTasks, _: dict = Depends(_require_traffic_user)) -> dict:
    with _database() as connection:
        row = connection.execute("SELECT * FROM traffic_jobs WHERE job_id=?", (job_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Traffic video job not found")
        if row["status"] == "processing":
            raise HTTPException(status_code=409, detail="This video is already processing")
        if row["status"] == "completed":
            raise HTTPException(status_code=409, detail="This video has already been processed")
        connection.execute(
            "UPDATE traffic_jobs SET status='processing',error_message=NULL,updated_at=? WHERE job_id=?",
            (_now(), job_id),
        )
    background_tasks.add_task(_process_job, job_id, row["stored_name"])
    return {"job_id": job_id, "status": "processing", "message": "Traffic video processing started on the local CPU"}


@router.get("/candidates")
def list_candidates(
    status: Literal["all", "needs_review", "approved", "rejected"] = "all",
    limit: int = 100,
    _: dict = Depends(_require_traffic_user),
) -> dict:
    safe_limit = max(1, min(limit, 200))
    with _database() as connection:
        if status == "all":
            rows = connection.execute(
                "SELECT * FROM traffic_candidates ORDER BY created_at DESC LIMIT ?", (safe_limit,)
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM traffic_candidates WHERE status=? ORDER BY created_at DESC LIMIT ?",
                (status, safe_limit),
            ).fetchall()
    return {"count": len(rows), "items": [_candidate(row) for row in rows]}


@router.post("/candidates/{candidate_id}/review")
def review_candidate(candidate_id: str, data: ReviewRequest, user: dict = Depends(_require_traffic_user)) -> dict:
    with _database() as connection:
        cursor = connection.execute("""
            UPDATE traffic_candidates
            SET status=?,notes=?,reviewed_at=?,reviewed_by=?
            WHERE candidate_id=? AND status='needs_review'
        """, (data.status, data.notes.strip(), _now(), user["user_id"], candidate_id))
        if cursor.rowcount != 1:
            exists = connection.execute(
                "SELECT 1 FROM traffic_candidates WHERE candidate_id=?", (candidate_id,)
            ).fetchone()
            if exists is None:
                raise HTTPException(status_code=404, detail="Candidate not found")
            raise HTTPException(status_code=409, detail="Candidate has already been reviewed")
        row = connection.execute(
            "SELECT * FROM traffic_candidates WHERE candidate_id=?", (candidate_id,)
        ).fetchone()
    return {"message": "Candidate review saved", "candidate": _candidate(row)}


@router.post("/demo-scenarios", status_code=201)
def create_demo_scenario(data: DemoScenarioRequest, user: dict = Depends(_require_traffic_user)) -> dict:
    scenarios = {
        "helmet_violation": ("Helmet violation — simulated demo scenario", "medium"),
        "triple_riding": ("Triple riding — simulated demo scenario", "high"),
        "wrong_way": ("Wrong-side driving — simulated demo scenario", "high"),
        "high_density": ("High traffic density — simulated demo scenario", "medium"),
    }
    label, severity = scenarios[data.scenario]
    with _database() as connection:
        candidate_id = _insert_candidate(
            connection, None, data.scenario, label, severity, None,
            "simulated_demo_scenario", status="needs_review",
        )
        row = connection.execute(
            "SELECT * FROM traffic_candidates WHERE candidate_id=?", (candidate_id,)
        ).fetchone()
    return {
        "message": "Simulated demo scenario added to the review queue. It is not an AI detection.",
        "candidate": _candidate(row),
        "created_by": user["username"],
    }
