from fastapi.testclient import TestClient

from app.main import app


SAMPLE_EVENT = {
    "schema_version": "1.0",
    "event_id": "8e1c9a20-1f01-4b7b-a70a-6b5f240ea100",
    "event_type": "crash.candidate",
    "module": "vehicle_sos",
    "device_id": "test-device-01",
    "observed_at": "2026-12-12T14:00:00Z",
    "confidence": 0.9,
    "severity": "high",
    "payload": {"test_event": True},
}


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json()["service"] == "road-rakshak-api"


def test_event_ingestion_is_idempotent(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "events.db"))
    with TestClient(app) as client:
        first = client.post("/api/v1/events", json=SAMPLE_EVENT)
        second = client.post("/api/v1/events", json=SAMPLE_EVENT)
        listing = client.get("/api/v1/events")

    assert first.status_code == 202
    assert first.json()["status"] == "accepted"
    assert second.status_code == 202
    assert second.json()["status"] == "duplicate"
    assert listing.status_code == 200
    assert listing.json()["count"] == 1


def test_invalid_confidence_is_rejected(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "events.db"))
    invalid = {
        **SAMPLE_EVENT,
        "event_id": "f15b4c5a-10b3-4495-8a18-fc3e3c2ce820",
        "confidence": 1.5,
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/events", json=invalid)
    assert response.status_code == 422
