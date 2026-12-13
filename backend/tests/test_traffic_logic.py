"""Phase 4: tracking, lane rule, violation candidates, model checks and upload validation."""
from pathlib import Path

import numpy as np
import pytest
from fastapi.testclient import TestClient

from app import traffic
from app.main import app

SAMPLE = Path(__file__).resolve().parents[2] / "dashboard" / "assets" / "samples" / "sample-lane.mp4"


def _box(x, label="car", confidence=0.9):
    return {"label": label, "confidence": confidence, "bbox": [x - 20, 80, x + 20, 100], "source": "onnx_model"}


def _login_owner(client):
    client.post("/api/v1/auth/setup-owner-admin",
                json={"full_name": "Test Owner", "username": "test.owner", "password": "Test-Only-Password-2026"})


def _run(client, monkeypatch, frames):
    """Process the sample clip with a scripted detector instead of a real model."""
    script = iter(frames)
    monkeypatch.setattr(traffic, "_load_model", lambda: (object(), ["car", "no_helmet"], None))
    monkeypatch.setattr(traffic, "_onnx_detections", lambda *_: next(script, []))
    job = client.post("/api/v1/traffic/videos", files={"file": ("clip.mp4", SAMPLE.read_bytes())}).json()
    client.post(f"/api/v1/traffic/videos/{job['job_id']}/process")
    finished = client.get(f"/api/v1/traffic/videos/{job['job_id']}").json()
    assert finished["status"] == "completed", finished["error_message"]
    return finished, client.get("/api/v1/traffic/candidates").json()["items"]


def test_new_vehicle_does_not_inherit_a_vanished_vehicles_track(monkeypatch):
    # First car drives right and leaves; later another car appears further left.
    frames = [[_box(100)], [_box(130)], [], [], [], [_box(90)], [_box(95)]]
    with TestClient(app) as client:
        _login_owner(client)
        job, candidates = _run(client, monkeypatch, frames)
    assert candidates == []
    assert job["vehicle_count"] == 2


def test_two_vehicles_side_by_side_keep_separate_tracks(monkeypatch):
    frames = [[_box(100), _box(200)], [_box(140), _box(240)], [_box(180), _box(280)]]
    with TestClient(app) as client:
        _login_owner(client)
        job, candidates = _run(client, monkeypatch, frames)
    assert job["vehicle_count"] == 2 and candidates == []


def test_wrong_way_vehicle_is_flagged_once_without_invented_confidence(monkeypatch):
    frames = [[_box(x)] for x in (250, 220, 190, 160, 130)]
    with TestClient(app) as client:
        _login_owner(client)
        _, candidates = _run(client, monkeypatch, frames)
    assert [c["event_type"] for c in candidates] == ["wrong_way_candidate"]
    assert candidates[0]["confidence"] is None


def test_one_rider_seen_in_many_frames_gives_one_candidate(monkeypatch):
    frames = [[_box(100 + 5 * i, "no_helmet", c)] for i, c in enumerate((0.5, 0.81, 0.6, 0.7))]
    with TestClient(app) as client:
        _login_owner(client)
        job, candidates = _run(client, monkeypatch, frames)
    assert [(c["event_type"], c["confidence"]) for c in candidates] == [("helmet_violation", 0.81)]
    assert job["summary"]["specialist_model_candidates"] == 1


@pytest.mark.parametrize("shape", [(1, 100, 85), (1, 84, 100)])
def test_detector_output_layouts_are_recognised(shape):
    assert traffic._detector_rows(np.zeros(shape), 80).shape[1] in (84, 85)


def test_output_that_does_not_match_the_labels_is_refused():
    with pytest.raises(ValueError, match="labels"):
        traffic._detector_rows(np.zeros((1, 1000)), 80)
    with pytest.raises(ValueError):
        traffic._detector_rows(np.zeros((1, 100, 85)), 3)


def test_broken_model_file_is_reported_not_claimed(tmp_path, monkeypatch):
    broken = tmp_path / "traffic.onnx"
    broken.write_bytes(b"not a model")
    monkeypatch.setenv("ROADRAKSHAK_TRAFFIC_MODEL", str(broken))
    with TestClient(app) as client:
        _login_owner(client)
        status = client.get("/api/v1/traffic/model-status").json()
    assert status["semantic_model_available"] is False
    assert "not used" in status["message"]


def test_unreadable_video_is_rejected_and_not_kept(tmp_path):
    with TestClient(app) as client:
        _login_owner(client)
        response = client.post("/api/v1/traffic/videos", files={"file": ("fake.mp4", b"x" * 4000)})
        assert response.status_code == 415
        assert client.get("/api/v1/traffic/videos").json()["count"] == 0
    assert list((tmp_path / "isolated_uploads").iterdir()) == []
