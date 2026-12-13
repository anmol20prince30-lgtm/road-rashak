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
        client.post(
            "/api/v1/auth/setup-owner-admin",
            json={"full_name": "Event Owner", "username": "event.owner", "password": "Test-Only-Password-2026"},
        )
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
        client.post(
            "/api/v1/auth/setup-owner-admin",
            json={"full_name": "Event Owner", "username": "event.owner", "password": "Test-Only-Password-2026"},
        )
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



def _create_owner_session(client):
    return client.post(
        "/api/v1/auth/setup-owner-admin",
        json={
            "full_name": "Traffic Test Admin",
            "username": "traffic.owner",
            "password": "TrafficOwnerPassword!2026",
        },
    )


def test_traffic_sample_video_upload_process_and_review(tmp_path, monkeypatch):
    from pathlib import Path

    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "traffic.db"))
    monkeypatch.setenv("ROADRAKSHAK_TRAFFIC_UPLOAD_DIR", str(tmp_path / "uploads"))
    sample_path = Path(__file__).resolve().parents[2] / "dashboard" / "assets" / "samples" / "sample-lane.mp4"

    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201

        model_status = client.get("/api/v1/traffic/model-status")
        assert model_status.status_code == 200
        assert model_status.json()["mode"] in {"opencv_motion_fallback", "onnx_cpu"}

        upload = client.post(
            "/api/v1/traffic/videos",
            files={"file": ("sample-lane.mp4", sample_path.read_bytes(), "video/mp4")},
        )
        assert upload.status_code == 201
        job_id = upload.json()["job_id"]
        assert upload.json()["status"] == "uploaded"

        preview = client.get(f"/api/v1/traffic/videos/{job_id}/file")
        assert preview.status_code == 200
        assert preview.headers["content-type"].startswith("video/")
        assert preview.headers["content-disposition"].startswith("inline;")

        started = client.post(f"/api/v1/traffic/videos/{job_id}/process")
        assert started.status_code == 202

        job = client.get(f"/api/v1/traffic/videos/{job_id}")
        assert job.status_code == 200
        assert job.json()["status"] == "completed"
        assert job.json()["summary"]["sampled_frames"] > 0
        assert job.json()["model_mode"] in {"opencv_motion_fallback", "onnx_cpu"}

        saved_settings = client.put(
            "/api/v1/traffic/settings",
            json={
                "lane_direction": "right_to_left",
                "density_medium_threshold": 4,
                "density_high_threshold": 8,
                "min_motion_area": 500,
                "sample_interval_ms": 750,
            },
        )
        assert saved_settings.status_code == 200
        assert client.get("/api/v1/traffic/settings").json()["lane_direction"] == "right_to_left"

        scenario = client.post(
            "/api/v1/traffic/demo-scenarios",
            json={"scenario": "helmet_violation"},
        )
        assert scenario.status_code == 201
        candidate = scenario.json()["candidate"]
        assert candidate["source"] == "simulated_demo_scenario"
        assert "simulated demo" in candidate["label"].lower()
        assert candidate["status"] == "needs_review"

        reviewed = client.post(
            f"/api/v1/traffic/candidates/{candidate['candidate_id']}/review",
            json={"status": "approved", "notes": "Reviewed in automated test"},
        )
        assert reviewed.status_code == 200
        assert reviewed.json()["candidate"]["status"] == "approved"


def test_driver_role_cannot_access_traffic_monitoring(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "traffic-role.db"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201

        registered = client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "Traffic Test Driver",
                "username": "traffic.driver",
                "password": "TrafficDriverPassword!2026",
                "role": "driver",
            },
        )
        assert registered.status_code == 201
        client.post("/api/v1/auth/logout")

        login = client.post(
            "/api/v1/auth/login",
            json={
                "username": "traffic.driver",
                "password": "TrafficDriverPassword!2026",
                "role": "driver",
            },
        )
        assert login.status_code == 200
        blocked = client.get("/api/v1/traffic/model-status")
        assert blocked.status_code == 403


def test_traffic_upload_rejects_unsupported_file_type(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "traffic-type.db"))
    monkeypatch.setenv("ROADRAKSHAK_TRAFFIC_UPLOAD_DIR", str(tmp_path / "uploads"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201
        response = client.post(
            "/api/v1/traffic/videos",
            files={"file": ("notes.txt", b"not a video", "text/plain")},
        )
    assert response.status_code == 415


def test_traffic_density_thresholds():
    from app.traffic import _density_level

    settings = {"density_medium_threshold": 3, "density_high_threshold": 7}
    assert _density_level(1, settings) == "low"
    assert _density_level(4, settings) == "medium"
    assert _density_level(7, settings) == "high"


def _register_and_login_driver(client):
    client.post("/api/v1/auth/logout")
    registered = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Safety Test Driver",
            "username": "safety.driver",
            "password": "SafetyDriverPassword!2026",
            "role": "driver",
        },
    )
    assert registered.status_code == 201
    return client.post(
        "/api/v1/auth/login",
        json={
            "username": "safety.driver",
            "password": "SafetyDriverPassword!2026",
            "role": "driver",
        },
    )


def test_driver_safety_session_and_simulated_alcohol_event(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "driver-safety.db"))
    with TestClient(app) as client:
        assert _create_owner_session(client).status_code == 201
        assert _register_and_login_driver(client).status_code == 200
        created = client.post("/api/v1/driver-safety/sessions")
        assert created.status_code == 201
        session_id = created.json()["session_id"]
        assert created.json()["calibrated"] is False

        demo = client.post("/api/v1/driver-safety/alcohol-demo", json={"level": "warning"})
        assert demo.status_code == 201
        assert demo.json()["is_simulated"] is True
        assert demo.json()["event"]["source"] == "simulated_demo_only"
        assert "SIMULATED" in demo.json()["event"]["label"]
        assert demo.json()["event"]["payload"]["real_sensor_connected"] is False

        listed = client.get("/api/v1/driver-safety/events")
        assert listed.status_code == 200
        event_id = listed.json()["items"][0]["event_id"]
        acknowledged = client.post(f"/api/v1/driver-safety/events/{event_id}/acknowledge")
        assert acknowledged.status_code == 200
        assert acknowledged.json()["event"]["acknowledged"] is True

        stopped = client.post(f"/api/v1/driver-safety/sessions/{session_id}/stop")
        assert stopped.status_code == 200
        assert stopped.json()["status"] == "stopped"


def test_driver_safety_frame_rejects_invalid_image(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "driver-frame.db"))
    with TestClient(app) as client:
        assert _create_owner_session(client).status_code == 201
        created = client.post("/api/v1/driver-safety/sessions")
        session_id = created.json()["session_id"]
        response = client.post(
            f"/api/v1/driver-safety/sessions/{session_id}/calibrate",
            files={"frame": ("frame.jpg", b"not-an-image", "image/jpeg")},
        )
        assert response.status_code == 400


def test_driver_safety_requires_driver_or_owner_role(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "driver-role.db"))
    with TestClient(app) as client:
        assert client.post("/api/v1/driver-safety/sessions").status_code == 401
        assert _create_owner_session(client).status_code == 201
        assert _register_and_login_driver(client).status_code == 200
        assert client.post("/api/v1/driver-safety/sessions").status_code == 201


def test_emergency_manual_sos_police_dispatch_and_resolve(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    import app.emergency_response as emergency

    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "emergency-flow.db"))
    with TestClient(app) as client:
        assert _create_owner_session(client).status_code == 201

        manual = client.post("/api/v1/emergency/alerts/manual-sos")
        assert manual.status_code == 201
        alert = manual.json()["alert"]
        assert alert["source"] == "manual_sos"
        assert alert["status"] == "open"
        assert manual.json()["is_simulated"] is True

        dispatch = client.post(f"/api/v1/emergency/alerts/{alert['alert_id']}/dispatch")
        assert dispatch.status_code == 200
        assert dispatch.json()["alert"]["status"] == "dispatched"

        resolved = client.post(
            f"/api/v1/emergency/alerts/{alert['alert_id']}/resolve",
            json={"note": "Resolved during automated workflow test"},
        )
        assert resolved.status_code == 200
        assert resolved.json()["alert"]["status"] == "resolved"
        assert [item["action"] for item in resolved.json()["alert"]["history"]][-1] == "alert_resolved"

        impact = client.post(
            "/api/v1/emergency/alerts/impact-simulation",
            json={"zone": "ZONE-B"},
        )
        assert impact.status_code == 201
        impact_alert = impact.json()["alert"]
        assert impact_alert["status"] == "awaiting_confirmation"
        assert impact.json()["cancel_window_seconds"] == 10

        cancelled = client.post(f"/api/v1/emergency/alerts/{impact_alert['alert_id']}/cancel")
        assert cancelled.status_code == 200
        assert cancelled.json()["alert"]["status"] == "cancelled"

        second_impact = client.post(
            "/api/v1/emergency/alerts/impact-simulation",
            json={"zone": "ZONE-C"},
        )
        second_id = second_impact.json()["alert"]["alert_id"]
        future = datetime.now(timezone.utc) + timedelta(seconds=11)
        monkeypatch.setattr(emergency, "_utc_now", lambda: future)
        listing = client.get("/api/v1/emergency/alerts")
        confirmed = next(item for item in listing.json()["items"] if item["alert_id"] == second_id)
        assert confirmed["status"] == "open"
        assert "impact_auto_confirmed" in [item["action"] for item in confirmed["history"]]


def test_emergency_driver_access_and_police_controls_are_role_protected(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "emergency-role.db"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201
        police_password = setup.json()["demo_accounts"][0]["password"]
        assert _register_and_login_driver(client).status_code == 200

        raised = client.post("/api/v1/emergency/alerts/manual-sos")
        assert raised.status_code == 201
        alert_id = raised.json()["alert"]["alert_id"]
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 1

        blocked_dispatch = client.post(f"/api/v1/emergency/alerts/{alert_id}/dispatch")
        assert blocked_dispatch.status_code == 403

        client.post("/api/v1/auth/logout")
        police_login = client.post("/api/v1/auth/login", json={
            "username": "demo.police",
            "password": police_password,
            "role": "traffic_police",
        })
        assert police_login.status_code == 200
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 1
        dispatched = client.post(f"/api/v1/emergency/alerts/{alert_id}/dispatch")
        assert dispatched.status_code == 200
        assert dispatched.json()["alert"]["status"] == "dispatched"


def test_emergency_impact_cannot_be_confirmed_before_ten_seconds(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "emergency-window.db"))
    with TestClient(app) as client:
        assert _create_owner_session(client).status_code == 201
        created = client.post("/api/v1/emergency/alerts/impact-simulation", json={"zone": "ZONE-A"})
        alert_id = created.json()["alert"]["alert_id"]
        early = client.post(f"/api/v1/emergency/alerts/{alert_id}/confirm")
        assert early.status_code == 409
        assert "10-second" in early.json()["detail"]


def test_admin_tools_overview_csv_and_role_protection(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "admin-overview.db"))
    monkeypatch.setenv("ROADRAKSHAK_BACKUP_DIR", str(tmp_path / "backups"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201
        event_response = client.post("/api/v1/events", json=SAMPLE_EVENT)
        assert event_response.status_code == 202
        overview = client.get("/api/v1/admin-tools/overview")
        assert overview.status_code == 200
        assert overview.json()["users"]["owner_admin"] == 1
        assert overview.json()["mode"] == "local_demo"

        exported = client.get("/api/v1/admin-tools/export.csv")
        assert exported.status_code == 200
        assert "text/csv" in exported.headers["content-type"]
        assert "record_type" in exported.text
        assert "Event API" in exported.text
        assert "password_hash" not in exported.text

        privacy = client.get("/api/v1/admin-tools/privacy-settings")
        assert privacy.status_code == 200
        assert privacy.json()["webcam_preview_blur"] is False

        assert _register_and_login_driver(client).status_code == 200
        assert client.get("/api/v1/admin-tools/overview").status_code == 403
        assert client.get("/api/v1/admin-tools/export.csv").status_code == 403


def test_admin_settings_and_retention_configuration(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "admin-settings.db"))
    monkeypatch.setenv("ROADRAKSHAK_BACKUP_DIR", str(tmp_path / "backups"))
    with TestClient(app) as client:
        assert _create_owner_session(client).status_code == 201
        saved = client.put("/api/v1/admin-tools/settings", json={
            "traffic_upload_retention_days": 14,
            "event_retention_days": 45,
            "backup_retention_count": 5,
            "webcam_preview_blur": True,
        })
        assert saved.status_code == 200
        assert saved.json()["settings"]["webcam_preview_blur"] is True
        assert saved.json()["settings"]["event_retention_days"] == 45
        assert client.get("/api/v1/admin-tools/privacy-settings").json()["webcam_preview_blur"] is True


def test_admin_reset_requires_password_and_preserves_accounts(tmp_path, monkeypatch):
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "admin-reset.db"))
    monkeypatch.setenv("ROADRAKSHAK_BACKUP_DIR", str(tmp_path / "backups"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201
        password = "TrafficOwnerPassword!2026"
        raised = client.post("/api/v1/emergency/alerts/manual-sos")
        assert raised.status_code == 201

        wrong = client.post("/api/v1/admin-tools/reset-demo-data", json={"password": "wrong-password"})
        assert wrong.status_code == 401
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 1

        reset = client.post("/api/v1/admin-tools/reset-demo-data", json={"password": password})
        assert reset.status_code == 200
        assert reset.json()["deleted"]["emergency_alerts"] == 1
        assert reset.json()["safety_backup"]["filename"].endswith(".zip")
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 0
        assert client.get("/api/v1/auth/admin/users").json()["count"] == 3
        assert client.get("/api/v1/auth/me").status_code == 200


def test_admin_backup_download_and_restore(tmp_path, monkeypatch):
    import io
    import zipfile

    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "admin-restore.db"))
    monkeypatch.setenv("ROADRAKSHAK_BACKUP_DIR", str(tmp_path / "backups"))
    with TestClient(app) as client:
        setup = _create_owner_session(client)
        assert setup.status_code == 201

        first = client.post("/api/v1/emergency/alerts/manual-sos")
        assert first.status_code == 201
        created_backup = client.post("/api/v1/admin-tools/backups")
        assert created_backup.status_code == 200
        filename = created_backup.json()["backup"]["filename"]

        second = client.post("/api/v1/emergency/alerts/impact-simulation", json={"zone": "ZONE-B"})
        assert second.status_code == 201
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 2

        downloaded = client.get(f"/api/v1/admin-tools/backups/{filename}")
        assert downloaded.status_code == 200
        with zipfile.ZipFile(io.BytesIO(downloaded.content)) as archive:
            assert "road_rakshak.db" in archive.namelist()

        restored = client.post(
            "/api/v1/admin-tools/backups/restore",
            data={"password": "TrafficOwnerPassword!2026"},
            files={"file": (filename, downloaded.content, "application/zip")},
        )
        assert restored.status_code == 200
        assert client.get("/api/v1/emergency/alerts").json()["count"] == 1
        assert client.get("/api/v1/auth/me").status_code == 200
        backups = client.get("/api/v1/admin-tools/backups")
        assert backups.status_code == 200
        assert backups.json()["count"] >= 2
