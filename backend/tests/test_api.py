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



def test_first_run_admin_setup_and_one_time_demo_credentials(tmp_path, monkeypatch):
    import sqlite3

    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "auth.db"))
    with TestClient(app) as client:
        before = client.get("/api/v1/auth/setup-status")
        assert before.status_code == 200
        assert before.json()["setup_required"] is True

        setup = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Project Owner",
                "username": "owner.admin",
                "password": "StrongOwnerPassword!2026",
            },
        )
        assert setup.status_code == 201
        payload = setup.json()
        assert payload["user"]["role"] == "owner_admin"
        assert {item["username"] for item in payload["demo_accounts"]} == {
            "demo.police",
            "demo.driver",
        }
        assert len(payload["demo_accounts"][0]["password"]) >= 16
        assert client.get("/api/v1/auth/me").status_code == 200

        again = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Second Owner",
                "username": "second.owner",
                "password": "AnotherStrongPassword!2026",
            },
        )
        assert again.status_code == 409
        assert client.get("/api/v1/auth/setup-status").json()["setup_complete"] is True

        police_demo = next(x for x in payload["demo_accounts"] if x["role"] == "traffic_police")
        client.post("/api/v1/auth/logout")
        demo_login = client.post(
            "/api/v1/auth/login",
            json={
                "username": police_demo["username"],
                "password": police_demo["password"],
                "role": "traffic_police",
            },
        )
        assert demo_login.status_code == 200
        assert demo_login.json()["user"]["is_demo"] is True

    with sqlite3.connect(tmp_path / "auth.db") as connection:
        stored = connection.execute(
            "SELECT password_hash FROM users WHERE username='owner.admin'"
        ).fetchone()[0]
    assert "StrongOwnerPassword!2026" not in stored
    assert stored.startswith("pbkdf2_sha256$")


def test_driver_registration_and_police_approval_flow(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "auth-flow.db"))
    with TestClient(app) as client:
        setup = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Project Owner",
                "username": "owner.admin",
                "password": "StrongOwnerPassword!2026",
            },
        )
        assert setup.status_code == 201

        driver = client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "Demo Driver",
                "username": "new.driver",
                "password": "StrongDriverPassword!2026",
                "role": "driver",
            },
        )
        assert driver.status_code == 201
        assert driver.json()["user"]["status"] == "active"

        police = client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "New Officer",
                "username": "new.police",
                "password": "StrongPolicePassword!2026",
                "role": "traffic_police",
            },
        )
        assert police.status_code == 201
        assert police.json()["user"]["status"] == "pending"
        police_id = police.json()["user"]["user_id"]

        pending_login = client.post(
            "/api/v1/auth/login",
            json={
                "username": "new.police",
                "password": "StrongPolicePassword!2026",
                "role": "traffic_police",
            },
        )
        assert pending_login.status_code == 403

        approved = client.post(f"/api/v1/auth/admin/users/{police_id}/approve")
        assert approved.status_code == 200
        assert approved.json()["user"]["status"] == "active"

        client.post("/api/v1/auth/logout")
        police_login = client.post(
            "/api/v1/auth/login",
            json={
                "username": "new.police",
                "password": "StrongPolicePassword!2026",
                "role": "traffic_police",
            },
        )
        assert police_login.status_code == 200


def test_authentication_and_role_protection(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "auth-protection.db"))
    with TestClient(app) as client:
        assert client.get("/api/v1/auth/me").status_code == 401
        setup = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Project Owner",
                "username": "owner.admin",
                "password": "StrongOwnerPassword!2026",
            },
        )
        assert setup.status_code == 201

        wrong_role = client.post(
            "/api/v1/auth/login",
            json={
                "username": "owner.admin",
                "password": "StrongOwnerPassword!2026",
                "role": "driver",
            },
        )
        assert wrong_role.status_code == 403

        users = client.get("/api/v1/auth/admin/users")
        assert users.status_code == 200
        assert users.json()["count"] == 3

        client.post("/api/v1/auth/logout")
        unauthorised = client.get("/api/v1/auth/admin/users")
        assert unauthorised.status_code == 401


def test_invalid_username_and_weak_password_are_rejected(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "auth-validation.db"))
    with TestClient(app) as client:
        invalid = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Project Owner",
                "username": "bad username",
                "password": "StrongOwnerPassword!2026",
            },
        )
        assert invalid.status_code == 422

        weak = client.post(
            "/api/v1/auth/setup-owner-admin",
            json={
                "full_name": "Project Owner",
                "username": "owner.admin",
                "password": "short",
            },
        )
        assert weak.status_code == 422


def test_dashboard_root_serves_landing_page():
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "ROAD RAKSHAK" in response.text
    assert 'id="languageToggle"' in response.text
