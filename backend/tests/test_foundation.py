"""Phase 1: event API access control, shared contract and SQLite handle cleanup."""
import json
import os
import sqlite3
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

SAMPLE = json.loads(
    (Path(__file__).resolve().parents[2] / "contracts" / "sample-crash-event.json").read_text(encoding="utf-8")
)
PASSWORD = "Test-Only-Password-2026"


def _setup_owner(client):
    response = client.post(
        "/api/v1/auth/setup-owner-admin",
        json={"full_name": "Test Owner", "username": "test.owner", "password": PASSWORD},
    )
    assert response.status_code == 201
    return {item["role"]: item for item in response.json()["demo_accounts"]}


def _login_demo(client, account):
    response = client.post(
        "/api/v1/auth/login",
        json={key: account[key] for key in ("username", "password", "role")},
    )
    assert response.status_code == 200


def test_tests_never_use_the_real_database():
    default = Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db"
    assert Path(os.environ["ROADRAKSHAK_DB_PATH"]) != default


def test_event_api_rejects_anonymous_requests():
    with TestClient(app) as client:
        assert client.post("/api/v1/events", json=SAMPLE).status_code == 401
        assert client.get("/api/v1/events").status_code == 401
        assert client.get(f"/api/v1/events/{SAMPLE['event_id']}").status_code == 401


def test_event_api_role_boundaries():
    url = f"/api/v1/events/{SAMPLE['event_id']}"
    with TestClient(app) as client:
        demos = _setup_owner(client)
        assert client.post("/api/v1/events", json=SAMPLE).status_code == 202
        assert client.get(url).json()["event_id"] == SAMPLE["event_id"]

        _login_demo(client, demos["traffic_police"])
        assert client.get("/api/v1/events").status_code == 200
        assert client.get(url).status_code == 200
        assert client.post("/api/v1/events", json=SAMPLE).status_code == 403

        _login_demo(client, demos["driver"])
        assert client.get("/api/v1/events").status_code == 403
        assert client.get(url).status_code == 403
        assert client.post("/api/v1/events", json=SAMPLE).status_code == 403


def test_backup_and_restore_close_every_sqlite_connection(monkeypatch):
    """Windows cannot delete or replace a database file while a handle is open."""
    real_connect = sqlite3.connect
    opened = []

    def recording_connect(*args, **kwargs):
        kwargs["check_same_thread"] = False
        connection = real_connect(*args, **kwargs)
        opened.append(connection)
        return connection

    with TestClient(app) as client:
        _setup_owner(client)
        monkeypatch.setattr(sqlite3, "connect", recording_connect)
        created = client.post("/api/v1/admin-tools/backups")
        assert created.status_code == 200
        archive = client.get(f"/api/v1/admin-tools/backups/{created.json()['backup']['filename']}")
        restored = client.post(
            "/api/v1/admin-tools/backups/restore",
            data={"password": PASSWORD},
            files={"file": ("backup.zip", archive.content, "application/zip")},
        )
        assert restored.status_code == 200, restored.text

    still_open = 0
    for connection in opened:
        try:
            connection.execute("SELECT 1")
            still_open += 1
        except sqlite3.ProgrammingError:
            pass
    assert opened and still_open == 0


def test_interrupted_video_processing_can_be_retried_after_restart(tmp_path):
    video = (Path(__file__).resolve().parents[2] / "dashboard" / "assets" / "samples" / "sample-lane.mp4").read_bytes()
    with TestClient(app) as client:
        _setup_owner(client)
        job = client.post("/api/v1/traffic/videos", files={"file": ("clip.mp4", video, "video/mp4")}).json()
    with sqlite3.connect(os.environ["ROADRAKSHAK_DB_PATH"]) as connection:
        connection.execute("UPDATE traffic_jobs SET status='processing'")
    connection.close()

    with TestClient(app) as client:
        client.post("/api/v1/auth/login",
                    json={"username": "test.owner", "password": PASSWORD, "role": "owner_admin"})
        restarted = client.get(f"/api/v1/traffic/videos/{job['job_id']}").json()
        assert restarted["status"] == "failed"
        assert "interrupted" in restarted["error_message"]
        assert client.post(f"/api/v1/traffic/videos/{job['job_id']}/process").status_code == 202
