from __future__ import annotations

import json
import mimetypes
import os
import sqlite3
import threading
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
VIOLATION_EVENTS = {"no_helmet": "helmet_violation", "triple_riding": "triple_riding"}
MODEL_INPUT_SIZE = 640
MAX_CANDIDATES_PER_TYPE = 10
# One video at a time: parallel decoding and inference would exhaust a 4 GB laptop.
PROCESSING_LOCK = threading.Lock()
_MODEL_LOCK = threading.Lock()
_MODEL_CACHE: dict = {}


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


def _detector_rows(output: np.ndarray, class_count: int) -> np.ndarray:
    """Return rows of [cx, cy, w, h, (objectness,) class scores...] or raise."""
    output = np.squeeze(np.asarray(output))
    widths = {class_count + 4, class_count + 5}  # YOLOv8-style, YOLOv5-style
    if output.ndim == 2:
        if output.shape[1] in widths:
            return output
        if output.shape[0] in widths:
            return output.T
    raise ValueError(
        f"Model output {output.shape} does not match {class_count} labels. "
        "Set ROADRAKSHAK_TRAFFIC_LABELS to the model's class names, in order."
    )


def _load_model():
    """Load and verify the optional model once. Returns (net, labels, problem)."""
    path = _model_path()
    if not path.is_file():
        return None, None, None
    labels = _model_labels()
    key = (str(path), path.stat().st_mtime, tuple(labels))
    with _MODEL_LOCK:
        if key not in _MODEL_CACHE:
            try:
                net = cv2.dnn.readNetFromONNX(str(path))
                net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
                net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)
                # A trial run proves this is a detector with the expected outputs.
                net.setInput(np.zeros((1, 3, MODEL_INPUT_SIZE, MODEL_INPUT_SIZE), dtype=np.float32))
                _detector_rows(net.forward(), len(labels))
                result = (net, labels, None)
            except ValueError as exc:
                result = (None, None, str(exc))
            except Exception:
                result = (None, None, "OpenCV could not load or run this ONNX file.")
            _MODEL_CACHE.clear()
            _MODEL_CACHE[key] = result
        return _MODEL_CACHE[key]


def _letterbox(frame: np.ndarray) -> tuple[np.ndarray, float, int, int]:
    """Fit the frame into the square model input without distorting shapes."""
    height, width = frame.shape[:2]
    scale = MODEL_INPUT_SIZE / max(height, width)
    new_w, new_h = max(1, round(width * scale)), max(1, round(height * scale))
    pad_x, pad_y = (MODEL_INPUT_SIZE - new_w) // 2, (MODEL_INPUT_SIZE - new_h) // 2
    canvas = np.full((MODEL_INPUT_SIZE, MODEL_INPUT_SIZE, 3), 114, dtype=np.uint8)
    canvas[pad_y:pad_y + new_h, pad_x:pad_x + new_w] = cv2.resize(frame, (new_w, new_h))
    return canvas, scale, pad_x, pad_y


def _onnx_detections(frame: np.ndarray, net, labels: list[str]) -> list[dict]:
    height, width = frame.shape[:2]
    canvas, scale, pad_x, pad_y = _letterbox(frame)
    net.setInput(cv2.dnn.blobFromImage(canvas, 1 / 255.0, swapRB=True, crop=False))
    output = _detector_rows(net.forward(), len(labels))
    has_objectness = output.shape[1] == len(labels) + 5

    boxes = []
    scores = []
    class_ids = []
    for row in output:
        if has_objectness:
            if row[4] < 0.35:
                continue
            class_scores = row[5:]
            class_id = int(np.argmax(class_scores))
            confidence = float(row[4]) * float(class_scores[class_id])
        else:
            class_scores = row[4:]
            class_id = int(np.argmax(class_scores))
            confidence = float(class_scores[class_id])
        if confidence < 0.35:
            continue
        if labels[class_id] not in VEHICLE_LABELS | {"person"} | CUSTOM_LABELS:
            continue
        cx, cy, box_w, box_h = [float(value) for value in row[:4]]
        if max(abs(cx), abs(cy), abs(box_w), abs(box_h)) <= 2:
            cx, cy, box_w, box_h = [value * MODEL_INPUT_SIZE for value in (cx, cy, box_w, box_h)]
        x1 = int(max(0, (cx - box_w / 2 - pad_x) / scale))
        y1 = int(max(0, (cy - box_h / 2 - pad_y) / scale))
        x2 = int(min(width, (cx + box_w / 2 - pad_x) / scale))
        y2 = int(min(height, (cy + box_h / 2 - pad_y) / scale))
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


class _Tracker:
    """Nearest-centre matching: one detection per track, unseen tracks expire."""

    def __init__(self, max_distance: float, max_missed: int = 2):
        self.max_distance = max_distance
        self.max_missed = max_missed
        self.tracks: list[dict] = []
        self._active: list[dict] = []

    def update(self, detections: list[dict], sample: int) -> list[tuple[dict, dict]]:
        self._active = [t for t in self._active if sample - t["sample"] <= self.max_missed]
        centres = [((d["bbox"][0] + d["bbox"][2]) // 2, (d["bbox"][1] + d["bbox"][3]) // 2) for d in detections]
        pairs = sorted(
            (float(np.hypot(c[0] - t["last"][0], c[1] - t["last"][1])), i, j)
            for i, t in enumerate(self._active)
            for j, c in enumerate(centres)
            if t["label"] == detections[j]["label"]
        )
        matched: dict[int, dict] = {}
        used: set[int] = set()
        for distance, i, j in pairs:
            if distance <= self.max_distance and i not in used and j not in matched:
                matched[j] = self._active[i]
                used.add(i)
        results = []
        for j, detection in enumerate(detections):
            track = matched.get(j)
            if track is None:
                track = {"label": detection["label"], "first": centres[j], "seen": 0,
                         "reported": False, "best": 0.0, "bbox": detection["bbox"]}
                self.tracks.append(track)
                self._active.append(track)
            track["last"] = centres[j]
            track["sample"] = sample
            track["seen"] += 1
            if (detection["confidence"] or 0) >= track["best"]:
                track["best"] = detection["confidence"] or 0
                track["bbox"] = detection["bbox"]
            results.append((track, detection))
        return results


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


def _fail_job(job_id: str, message: str) -> None:
    with _database() as connection:
        connection.execute(
            "UPDATE traffic_jobs SET status='failed',error_message=?,updated_at=? WHERE job_id=?",
            (message[:300], _now(), job_id),
        )


def _process_job(job_id: str, stored_name: str) -> None:
    with PROCESSING_LOCK:
        try:
            _analyse_video(job_id, stored_name)
        except Exception as exc:
            _fail_job(job_id, f"Processing failed: {exc}")


def _analyse_video(job_id: str, stored_name: str) -> None:
    video_path = _upload_dir() / stored_name
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        _fail_job(job_id, "Video could not be opened. Try a standard MP4/H.264 clip.")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    duration = round(frame_count / fps, 2) if fps > 0 else None
    settings = _settings()
    net, labels, _ = _load_model()
    mode = "onnx_cpu" if net is not None else "opencv_motion_fallback"
    subtractor = cv2.createBackgroundSubtractorMOG2(history=90, varThreshold=35, detectShadows=False)

    frame_step = max(1, int((fps or 15) * settings["sample_interval_ms"] / 1000))
    sampled = 0
    total_detections = 0
    peak_objects = 0
    per_frame_counts = []
    vehicles = violations = None
    wrong_way: list[dict] = []
    truncated = False

    try:
        frame_index = 0
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            if frame_index % frame_step == 0:
                if sampled >= MAX_SAMPLED_FRAMES:
                    truncated = True
                    break
                if max(frame.shape[:2]) > 960:
                    scale = 960 / max(frame.shape[:2])
                    frame = cv2.resize(frame, (int(frame.shape[1] * scale), int(frame.shape[0] * scale)))
                if net is not None:
                    detections = _onnx_detections(frame, net, labels)
                else:
                    detections = _motion_detections(frame, subtractor, settings["min_motion_area"])
                sampled += 1
                total_detections += len(detections)
                current_vehicles = [d for d in detections if d["label"] in VEHICLE_LABELS]
                count_for_density = len(current_vehicles) if net is not None else len(detections)
                peak_objects = max(peak_objects, count_for_density)
                per_frame_counts.append(count_for_density)

                if net is not None:
                    if vehicles is None:
                        # Distances are measured on the resized frame.
                        limit = max(55, frame.shape[1] * 0.16)
                        vehicles, violations = _Tracker(limit), _Tracker(limit)
                    violations.update([d for d in detections if d["label"] in VIOLATION_EVENTS], sampled)
                    for track, detection in vehicles.update(current_vehicles, sampled):
                        if track["seen"] >= 3 and not track["reported"] and _direction_is_wrong(
                            track["first"], track["last"], settings["lane_direction"]
                        ):
                            track["reported"] = True
                            wrong_way.append(detection)
            frame_index += 1
    finally:
        cap.release()

    if sampled == 0:
        _fail_job(job_id, "No readable frames were found in this video.")
        return

    mean_objects = round(float(np.mean(per_frame_counts)), 2)
    density = _density_level(peak_objects, settings)
    violation_candidates = 0
    with _database() as connection:
        for detection in wrong_way[:MAX_CANDIDATES_PER_TYPE]:
            # A lane rule has no probability of its own, so no confidence is shown.
            _insert_candidate(
                connection, job_id, "wrong_way_candidate",
                "Wrong-way movement candidate — human review required",
                "high", None, "onnx_model_plus_lane_rule", bbox=detection["bbox"],
            )
        for label, event_type in VIOLATION_EVENTS.items():
            found = [t for t in (violations.tracks if violations else []) if t["label"] == label]
            for track in found[:MAX_CANDIDATES_PER_TYPE]:
                _insert_candidate(
                    connection, job_id, event_type,
                    "Specialist model candidate — human review required",
                    "medium", track["best"], "custom_onnx_class", bbox=track["bbox"],
                )
                violation_candidates += 1

    disclaimer = (
        "ONNX detections are model candidates and need human review."
        if net is not None else
        "OpenCV background subtraction finds moving regions only; it does not identify vehicles, helmets or riders."
    )
    if truncated:
        analysed = round(sampled * frame_step / (fps or 15))
        disclaimer += f" Only the first {analysed} seconds of this video were analysed."
    summary = {
        "sampled_frames": sampled,
        "sample_interval_ms": settings["sample_interval_ms"],
        "truncated": truncated,
        "mean_objects_per_sample": mean_objects,
        "peak_objects_per_sample": peak_objects,
        "wrong_way_candidates": len(wrong_way),
        "specialist_model_candidates": violation_candidates,
        "lane_direction": settings["lane_direction"],
        "density_method": "vehicle detections" if net is not None else "motion-object estimate",
        "detection_disclaimer": disclaimer,
    }
    # Count vehicles seen in at least two samples, so one-frame flickers are ignored.
    vehicle_count = sum(t["seen"] >= 2 for t in vehicles.tracks) if vehicles else (0 if net is not None else None)
    with _database() as connection:
        connection.execute("""
            UPDATE traffic_jobs
            SET status='completed',duration_seconds=?,width=?,height=?,fps=?,model_mode=?,
                moving_objects=?,vehicle_count=?,density_level=?,summary_json=?,updated_at=?
            WHERE job_id=?
        """, (
            duration, width, height, fps, mode, total_detections,
            vehicle_count, density, json.dumps(summary), _now(), job_id,
        ))


@router.get("/model-status")
def model_status(_: dict = Depends(_require_traffic_user)) -> dict:
    path = _model_path()
    net, labels, problem = _load_model()
    if net is None:
        return {
            "mode": "opencv_motion_fallback",
            "semantic_model_available": False,
            "model_name": None,
            "message": (f"ONNX model was not used: {problem} " if problem else "No ONNX traffic model found. ")
            + "Only moving regions can be estimated; vehicles and violations are not semantically identified.",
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
    probe = cv2.VideoCapture(str(destination))
    readable, _ = probe.read()
    probe.release()
    if not readable:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=415, detail="This file is not a readable video. Try a standard MP4 (H.264) clip.")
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
