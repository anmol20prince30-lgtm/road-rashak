"""Driver Safety timing, session and upload rules.

The face detector and clock are replaced, so these tests check the alert logic
only. They say nothing about detection accuracy on a real face.
"""
from __future__ import annotations

from types import SimpleNamespace

import cv2
import numpy as np
import pytest
from fastapi.testclient import TestClient

from app import driver_safety
from app.main import app

FACE = (110, 70, 100, 100)  # centred in a 320x240 frame
JPEG = cv2.imencode(".jpg", np.zeros((240, 320, 3), np.uint8))[1].tobytes()
API = "/api/v1/driver-safety"


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        response = test_client.post(
            "/api/v1/auth/setup-owner-admin",
            json={"full_name": "Test Owner", "username": "test-owner", "password": "Test-only-owner-password"},
        )
        assert response.status_code == 201
        yield test_client


@pytest.fixture
def scene(monkeypatch):
    scene = SimpleNamespace(now=5.0, face=FACE, eyes=2)
    monkeypatch.setattr(driver_safety, "time", SimpleNamespace(monotonic=lambda: scene.now))
    monkeypatch.setattr(driver_safety, "_detect_face_and_eyes", lambda frame: (scene.face, scene.eyes, 320, 240))
    return scene


def _upload(client, session_id, action, data=JPEG):
    return client.post(f"{API}/sessions/{session_id}/{action}", files={"frame": ("f.jpg", data, "image/jpeg")})


def _calibrated(client):
    session_id = client.post(f"{API}/sessions").json()["session_id"]
    assert _upload(client, session_id, "calibrate").status_code == 200
    return session_id


def _watch(client, session_id, scene, seconds, step=0.5):
    events, last = [], None
    for _ in range(int(seconds / step) + 1):
        last = _upload(client, session_id, "frame").json()
        events += [(item["event_type"], item["severity"]) for item in last["new_events"]]
        scene.now += step
    return events, last


def test_calibration_requires_visible_eyes_and_invalidates_previous_baseline(client, scene):
    session_id = client.post(f"{API}/sessions").json()["session_id"]

    # First calibration must fail when the face is detected but no eyes are visible.
    scene.eyes = 0
    rejected = _upload(client, session_id, "calibrate")
    assert rejected.status_code == 422
    assert "Eyes not detected" in rejected.json()["detail"]
    assert _upload(client, session_id, "frame").status_code == 409

    with driver_safety._database() as connection:
        row = connection.execute(
            "SELECT calibrated,baseline_x,baseline_y FROM driver_safety_sessions WHERE session_id=?",
            (session_id,),
        ).fetchone()
    assert tuple(row) == (0, None, None)

    # A valid calibration works, but a later failed recalibration must invalidate it.
    scene.eyes = 2
    assert _upload(client, session_id, "calibrate").status_code == 200
    scene.eyes = 0
    rejected_again = _upload(client, session_id, "calibrate")
    assert rejected_again.status_code == 422
    assert _upload(client, session_id, "frame").status_code == 409


def test_detector_refuses_ambiguous_multiple_face_frames(monkeypatch):
    fake_faces = SimpleNamespace(
        empty=lambda: False,
        detectMultiScale=lambda *args, **kwargs: [(20, 20, 80, 80), (130, 20, 120, 120)],
    )
    fake_eyes = SimpleNamespace(empty=lambda: False)
    monkeypatch.setattr(driver_safety, "_FACE_CASCADE", fake_faces)
    monkeypatch.setattr(driver_safety, "_EYE_CASCADE", fake_eyes)
    frame = np.zeros((240, 320, 3), dtype=np.uint8)

    face, eyes, width, height = driver_safety._detect_face_and_eyes(frame)
    assert face is None
    assert eyes == 0
    assert (width, height) == (320, 240)


def test_old_unacknowledged_events_are_prioritised_and_paginated(client):
    owner = client.get("/api/v1/auth/me").json()["user"]
    now = "2026-12-13T10:00:00+00:00"
    old = "2020-01-01T00:00:00+00:00"
    with driver_safety._database() as connection:
        for index in range(45):
            connection.execute(
                """
                INSERT INTO driver_safety_events(
                    event_id,user_id,session_id,event_type,severity,label,source,
                    created_at,acknowledged_at,payload_json
                ) VALUES(?,?,NULL,?,?,?,?,?,?,?)
                """,
                (f"ack-{index}", owner["user_id"], "attention_shift", "low",
                 f"Acknowledged {index}", "test", now, now, "{}"),
            )
        for index in range(3):
            connection.execute(
                """
                INSERT INTO driver_safety_events(
                    event_id,user_id,session_id,event_type,severity,label,source,
                    created_at,acknowledged_at,payload_json
                ) VALUES(?,?,NULL,?,?,?,?,?,NULL,?)
                """,
                (f"pending-{index}", owner["user_id"], "face_not_visible", "medium",
                 f"Pending {index}", "test", old, "{}"),
            )

    first = client.get(f"{API}/events?limit=2&offset=0").json()
    second = client.get(f"{API}/events?limit=2&offset=2").json()
    assert first["pending_count"] == 3
    assert [item["event_id"] for item in first["items"]] == ["pending-0", "pending-1"]
    assert second["items"][0]["event_id"] == "pending-2"
    assert first["has_more"] is True
    assert second["next_offset"] == 4


def test_eye_loss_escalates_to_high_despite_cooldown(client, scene):
    session_id = _calibrated(client)
    scene.eyes = 0
    events, last = _watch(client, session_id, scene, 6)
    assert events == [("eye_visibility_loss", "medium"), ("eye_visibility_loss", "high")]
    assert last["alert_level"] == "high"


def test_first_event_is_not_lost_soon_after_boot(client, scene):
    session_id = _calibrated(client)
    scene.face = None
    events, _ = _watch(client, session_id, scene, 3)
    assert events == [("face_not_visible", "medium")]


def test_a_pause_in_frames_is_not_counted_as_absence(client, scene):
    session_id = _calibrated(client)
    scene.face = None
    _upload(client, session_id, "frame")
    scene.now += 60
    result = _upload(client, session_id, "frame").json()
    assert result["new_events"] == []
    assert result["alert_level"] == "normal"


def test_attention_cue_needs_a_sustained_shift(client, scene):
    session_id = _calibrated(client)
    scene.face = (0, 70, 100, 100)
    assert _watch(client, session_id, scene, 1)[0] == []
    events, last = _watch(client, session_id, scene, 1.5)
    assert events == [("attention_shift", "medium")]
    assert last["status"] == "possible_attention_shift"


def test_new_session_and_restart_close_abandoned_sessions(client):
    first = client.post(f"{API}/sessions").json()["session_id"]
    second = client.post(f"{API}/sessions").json()["session_id"]

    def statuses():
        with driver_safety._database() as connection:
            return dict(connection.execute("SELECT session_id,status FROM driver_safety_sessions").fetchall())

    assert statuses() == {first: "stopped", second: "active"}
    assert _upload(client, first, "frame").status_code == 409
    driver_safety.initialise_driver_safety_database()
    assert statuses()[second] == "stopped"


def test_another_user_cannot_use_a_session_or_its_events(client, scene):
    session_id = _calibrated(client)
    event_id = client.post(f"{API}/alcohol-demo", json={"level": "clear"}).json()["event"]["event_id"]
    account = {"username": "test-driver", "password": "Test-only-driver-password", "role": "driver"}
    client.post("/api/v1/auth/register", json={"full_name": "Test Driver", **account})
    assert client.post("/api/v1/auth/login", json=account).status_code == 200
    assert _upload(client, session_id, "frame").status_code == 404
    assert client.post(f"{API}/sessions/{session_id}/stop").status_code == 404
    assert client.post(f"{API}/events/{event_id}/acknowledge").status_code == 404
    assert client.get(f"{API}/events").json()["count"] == 0


def test_police_and_signed_out_users_are_refused(client):
    account = {"username": "test-police", "password": "Test-only-police-password", "role": "traffic_police"}
    user_id = client.post("/api/v1/auth/register", json={"full_name": "Test Police", **account}).json()["user"]["user_id"]
    client.post(f"/api/v1/auth/admin/users/{user_id}/approve")
    assert client.post("/api/v1/auth/login", json=account).status_code == 200
    assert client.post(f"{API}/sessions").status_code == 403
    client.cookies.clear()
    assert client.post(f"{API}/sessions").status_code == 401


@pytest.mark.parametrize("extension", [".jpg", ".png"])
def test_oversized_dimensions_are_refused_before_decoding(client, extension, monkeypatch):
    session_id = client.post(f"{API}/sessions").json()["session_id"]
    huge = cv2.imencode(extension, np.zeros((3000, 3000), np.uint8))[1].tobytes()
    assert len(huge) < driver_safety.MAX_FRAME_BYTES
    monkeypatch.setattr(driver_safety.cv2, "imdecode", lambda *args: pytest.fail("decoded an oversized frame"))
    assert _upload(client, session_id, "calibrate", huge).status_code == 413


def test_frame_processing_stores_no_image(client, scene, tmp_path):
    session_id = _calibrated(client)
    scene.face = None
    before = {path for path in tmp_path.rglob("*") if path.is_file()}
    _watch(client, session_id, scene, 3)
    assert {path for path in tmp_path.rglob("*") if path.is_file()} == before
    payloads = [item["payload"] for item in client.get(f"{API}/events").json()["items"]]
    assert payloads == [{}]
