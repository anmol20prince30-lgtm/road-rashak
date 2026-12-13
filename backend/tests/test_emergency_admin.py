"""Emergency workflow and Admin Command Centre rules (all data is simulated)."""
from __future__ import annotations

import csv
import io
import os
import sqlite3
import threading
import zipfile

import pytest
from fastapi.testclient import TestClient

from app import admin_tools
from app.main import app

PASSWORD = "Test-only-owner-password"
EMERGENCY = "/api/v1/emergency/alerts"
ADMIN = "/api/v1/admin-tools"
LONG_AGO = "2020-01-01T00:00:00+00:00"


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        response = test_client.post(
            "/api/v1/auth/setup-owner-admin",
            json={"full_name": "Test Owner", "username": "test-owner", "password": PASSWORD},
        )
        assert response.status_code == 201
        yield test_client


def _sql(statement, *values):
    connection = sqlite3.connect(os.environ["ROADRAKSHAK_DB_PATH"])
    try:
        rows = connection.execute(statement, values).fetchall()
        connection.commit()
        return rows
    finally:
        connection.close()


def _settings(client, event_days):
    return client.put(f"{ADMIN}/settings", json={
        "traffic_upload_retention_days": 30, "event_retention_days": event_days,
        "backup_retention_count": 7, "webcam_preview_blur": False,
    })


@pytest.mark.parametrize("path,body", [("manual-sos", {"zone": "ZONE-C"}), ("impact-simulation", {"zone": "ZONE-C"})])
def test_repeat_presses_keep_one_active_alert(client, path, body):
    first = client.post(f"{EMERGENCY}/{path}", json=body)
    again = client.post(f"{EMERGENCY}/{path}", json=body)
    assert (first.status_code, again.status_code) == (201, 200)
    assert again.json()["duplicate"] is True
    assert again.json()["alert"]["alert_id"] == first.json()["alert"]["alert_id"]
    assert first.json()["alert"]["zone"] == "ZONE-C"
    client.post(f"{EMERGENCY}/{first.json()['alert']['alert_id']}/cancel")
    assert client.post(f"{EMERGENCY}/{path}", json=body).status_code == 201


def test_parallel_dispatch_happens_once(client):
    for _ in range(5):
        alert_id = client.post(f"{EMERGENCY}/manual-sos").json()["alert"]["alert_id"]
        codes: list[int] = []
        threads = [
            threading.Thread(target=lambda: codes.append(client.post(f"{EMERGENCY}/{alert_id}/dispatch").status_code))
            for _ in range(6)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        assert sorted(codes) == [200, 409, 409, 409, 409, 409]
        actions = _sql("SELECT COUNT(*) FROM emergency_actions WHERE alert_id=? AND action='ambulance_dispatched'", alert_id)
        assert actions[0][0] == 1
        client.post(f"{EMERGENCY}/{alert_id}/resolve", json={})


def test_admin_overview_applies_the_cancellation_timeout(client):
    client.post(f"{EMERGENCY}/impact-simulation", json={"zone": "ZONE-A"})
    _sql("UPDATE emergency_alerts SET confirmation_deadline=?", LONG_AGO)
    emergency = client.get(f"{ADMIN}/overview").json()["emergency"]
    assert (emergency["awaiting_confirmation"], emergency["open"]) == (0, 1)


def test_csv_export_neutralises_formulas(client):
    alert_id = client.post(f"{EMERGENCY}/manual-sos").json()["alert"]["alert_id"]
    client.post(f"{EMERGENCY}/{alert_id}/resolve", json={"note": "=HYPERLINK(\"http://example.invalid\")"})
    response = client.get(f"{ADMIN}/export.csv")
    assert response.content.startswith(b"\xef\xbb\xbf")
    cells = [cell for row in csv.reader(io.StringIO(response.content.decode("utf-8-sig"))) for cell in row]
    assert not [cell for cell in cells if cell.startswith("=")]
    assert any(cell.startswith("'=HYPERLINK") for cell in cells)


def test_retention_keeps_unanswered_alerts_and_backs_up_first(client):
    client.post(f"{EMERGENCY}/manual-sos")
    finished = client.post(f"{EMERGENCY}/impact-simulation", json={"zone": "ZONE-A"}).json()["alert"]["alert_id"]
    client.post(f"{EMERGENCY}/{finished}/cancel")
    _sql("UPDATE emergency_alerts SET created_at=?", LONG_AGO)
    result = _settings(client, 7)
    assert result.json()["retention_applied"]["emergency_alerts"] == 1
    assert client.get(EMERGENCY).json()["count"] == 1
    names = [item["filename"] for item in client.get(f"{ADMIN}/backups").json()["items"]]
    assert any("pre_settings" in name for name in names)


def test_startup_keeps_records_when_the_backup_fails(client, monkeypatch):
    alert_id = client.post(f"{EMERGENCY}/manual-sos").json()["alert"]["alert_id"]
    client.post(f"{EMERGENCY}/{alert_id}/resolve", json={})
    _sql("UPDATE emergency_alerts SET created_at=?", LONG_AGO)

    def disk_full(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr(admin_tools, "_create_backup", disk_full)
    admin_tools.run_daily_maintenance()
    assert client.get(EMERGENCY).json()["count"] == 1


def test_active_alerts_are_listed_before_newer_closed_ones(client):
    active = client.post(f"{EMERGENCY}/manual-sos").json()["alert"]["alert_id"]
    closed = client.post(f"{EMERGENCY}/impact-simulation", json={"zone": "ZONE-A"}).json()["alert"]["alert_id"]
    client.post(f"{EMERGENCY}/{closed}/cancel")
    assert client.get(f"{EMERGENCY}?limit=1").json()["items"][0]["alert_id"] == active


def test_backup_holds_no_sign_ins_and_reports_if_restorable(client, tmp_path, monkeypatch):
    backup = client.post(f"{ADMIN}/backups").json()["backup"]
    assert backup["restorable"] is True
    data = client.get(f"{ADMIN}/backups/{backup['filename']}").content
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        archive.extract("road_rakshak.db", tmp_path / "unpacked")
    connection = sqlite3.connect(tmp_path / "unpacked" / "road_rakshak.db")
    try:
        assert connection.execute("SELECT COUNT(*) FROM auth_sessions").fetchone()[0] == 0
    finally:
        connection.close()
    assert client.get("/api/v1/auth/me").status_code == 200
    monkeypatch.setattr(admin_tools, "MAX_BACKUP_UPLOAD_BYTES", 10)
    assert client.get(f"{ADMIN}/backups").json()["items"][0]["restorable"] is False


def test_damaged_backup_is_rejected_cleanly(client):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("road_rakshak.db", os.urandom(64) * 100)
    damaged = bytearray(buffer.getvalue())
    start = 30 + len("road_rakshak.db")
    damaged[start:start + 20] = b"\xff" * 20
    response = client.post(
        f"{ADMIN}/backups/restore", data={"password": PASSWORD},
        files={"file": ("x.zip", bytes(damaged), "application/zip")},
    )
    assert response.status_code == 400
    assert client.get("/api/v1/auth/me").status_code == 200


def test_reset_and_restore_wait_for_video_processing(client):
    columns = [row[1] for row in _sql("PRAGMA table_info(traffic_jobs)")]
    values = {column: 0 for column in columns}
    values.update(job_id="test-job", status="processing", created_at=LONG_AGO)
    _sql(f"INSERT INTO traffic_jobs({','.join(columns)}) VALUES({','.join('?' * len(columns))})",
         *[values[column] for column in columns])
    assert client.post(f"{ADMIN}/reset-demo-data", json={"password": PASSWORD}).status_code == 409
    restore = client.post(f"{ADMIN}/backups/restore", data={"password": PASSWORD},
                          files={"file": ("x.zip", b"PK", "application/zip")})
    assert restore.status_code == 409
