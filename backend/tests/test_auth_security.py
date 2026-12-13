"""Phase 3: password rules, sessions, lockout, roles and demo account recovery."""
import os
import sqlite3
from contextlib import closing

from fastapi.testclient import TestClient

from app import auth
from app.main import app

PASSWORD = "Test-Only-Password-2026"


def _setup(client):
    response = client.post("/api/v1/auth/setup-owner-admin",
                           json={"full_name": "Test Owner", "username": "test.owner", "password": PASSWORD})
    assert response.status_code == 201
    return {item["role"]: item for item in response.json()["demo_accounts"]}


def _login(client, username, password, role):
    return client.post("/api/v1/auth/login", json={"username": username, "password": password, "role": role})


def _db():
    return closing(sqlite3.connect(os.environ["ROADRAKSHAK_DB_PATH"]))


def test_passwords_are_hashed_and_weak_ones_rejected():
    with TestClient(app) as client:
        _setup(client)
        for weak in (" " * 12, "a" * 14, "long.username1"):
            body = {"full_name": "Weak User", "username": "long.username1", "password": weak, "role": "driver"}
            assert client.post("/api/v1/auth/register", json=body).status_code == 422, weak
        with _db() as connection:
            hashes = [row[0] for row in connection.execute("SELECT password_hash FROM users")]
    assert all(value.startswith("pbkdf2_sha256$") and PASSWORD not in value for value in hashes)


def test_session_expires_logs_out_and_cookie_is_protected():
    with TestClient(app) as client:
        _setup(client)
        cookie = _login(client, "test.owner", PASSWORD, "owner_admin").headers["set-cookie"].lower()
        assert "httponly" in cookie and "samesite=strict" in cookie
        token = client.cookies["rr_session"]
        with _db() as connection:
            assert token not in [row[0] for row in connection.execute("SELECT token_hash FROM auth_sessions")]
            connection.execute("UPDATE auth_sessions SET expires_at='2000-01-01T00:00:00+00:00'")
            connection.commit()
        assert client.get("/api/v1/auth/me").status_code == 401
        _login(client, "test.owner", PASSWORD, "owner_admin")
        token = client.cookies["rr_session"]
        client.post("/api/v1/auth/logout")
        assert TestClient(app, cookies={"rr_session": token}).get("/api/v1/auth/me").status_code == 401


def test_persistent_progressive_login_lockout_survives_app_state_reset(monkeypatch):
    now = [1_800_000_000.0]
    monkeypatch.setattr(auth.time, "time", lambda: now[0])
    with TestClient(app) as client:
        _setup(client)
        for _ in range(auth.MAX_LOGIN_FAILURES):
            assert _login(client, "test.owner", "wrong", "owner_admin").status_code == 401

        auth.FAILED_LOGINS.clear()
        auth.initialise_auth_database()
        locked = _login(client, "test.owner", PASSWORD, "owner_admin")
        assert locked.status_code == 429
        assert int(locked.headers["retry-after"]) in range(1, auth.LOGIN_LOCK_SECONDS + 2)

        now[0] += auth.LOGIN_LOCK_SECONDS + 2
        for _ in range(auth.MAX_LOGIN_FAILURES):
            assert _login(client, "test.owner", "wrong", "owner_admin").status_code == 401
        locked_again = _login(client, "test.owner", PASSWORD, "owner_admin")
        assert locked_again.status_code == 429
        assert int(locked_again.headers["retry-after"]) > auth.LOGIN_LOCK_SECONDS
        with _db() as connection:
            state = connection.execute(
                "SELECT failures,lock_level FROM auth_login_attempts WHERE username='test.owner'"
            ).fetchone()
        assert state == (0, 2)


def test_only_the_owner_can_reset_demo_passwords():
    url = "/api/v1/auth/admin/demo-accounts/reset"
    with TestClient(app) as owner:
        old = _setup(owner)["driver"]
        assert TestClient(app).post(url).status_code == 401
        driver = TestClient(app)
        assert _login(driver, old["username"], old["password"], "driver").status_code == 200
        assert driver.post(url).status_code == 403

        new = {item["role"]: item for item in owner.post(url).json()["demo_accounts"]}["driver"]
        assert driver.get("/api/v1/auth/me").status_code == 401
        assert _login(driver, old["username"], old["password"], "driver").status_code == 401
        assert _login(driver, new["username"], new["password"], "driver").status_code == 200



def test_owner_can_disable_and_reenable_police_accounts_and_revoke_sessions():
    with TestClient(app) as owner:
        demos = _setup(owner)
        police = TestClient(app)
        account = demos["traffic_police"]
        assert _login(police, account["username"], account["password"], "traffic_police").status_code == 200
        police_user = next(item for item in owner.get("/api/v1/auth/admin/users").json()["items"]
                           if item["role"] == "traffic_police")

        disabled = owner.post(f"/api/v1/auth/admin/users/{police_user['user_id']}/disable")
        assert disabled.status_code == 200 and disabled.json()["user"]["is_disabled"] is True
        assert police.get("/api/v1/auth/me").status_code == 401
        assert _login(police, account["username"], account["password"], "traffic_police").status_code == 403

        enabled = owner.post(f"/api/v1/auth/admin/users/{police_user['user_id']}/enable")
        assert enabled.status_code == 200 and enabled.json()["user"]["is_disabled"] is False
        assert _login(police, account["username"], account["password"], "traffic_police").status_code == 200


def test_user_can_change_password_and_revoke_other_sessions():
    with TestClient(app) as owner:
        _setup(owner)
        second = TestClient(app)
        assert _login(second, "test.owner", PASSWORD, "owner_admin").status_code == 200
        new_password = "Changed-Owner-Password-2027!"
        changed = owner.post("/api/v1/auth/change-password", json={
            "current_password": PASSWORD, "new_password": new_password,
        })
        assert changed.status_code == 200
        assert owner.get("/api/v1/auth/me").status_code == 200
        assert second.get("/api/v1/auth/me").status_code == 401
        assert _login(TestClient(app), "test.owner", PASSWORD, "owner_admin").status_code == 401
        assert _login(TestClient(app), "test.owner", new_password, "owner_admin").status_code == 200


def test_password_change_rejects_wrong_current_and_reused_password():
    with TestClient(app) as owner:
        _setup(owner)
        wrong = owner.post("/api/v1/auth/change-password", json={
            "current_password": "wrong-current-password", "new_password": "Another-Strong-Password-2027!",
        })
        assert wrong.status_code == 401
        reused = owner.post("/api/v1/auth/change-password", json={
            "current_password": PASSWORD, "new_password": PASSWORD,
        })
        assert reused.status_code == 422


def test_restore_old_backup_preserves_current_password_after_password_change():
    with TestClient(app) as owner:
        _setup(owner)
        filename = owner.post("/api/v1/admin-tools/backups").json()["backup"]["filename"]
        archive = owner.get(f"/api/v1/admin-tools/backups/{filename}").content
        new_password = "New-Current-Owner-Password-2027!"
        assert owner.post("/api/v1/auth/change-password", json={
            "current_password": PASSWORD, "new_password": new_password,
        }).status_code == 200
        restored = owner.post(
            "/api/v1/admin-tools/backups/restore",
            data={"password": new_password},
            files={"file": ("older-backup.zip", archive, "application/zip")},
        )
        assert restored.status_code == 200
        assert owner.get("/api/v1/auth/me").status_code == 200
        assert _login(TestClient(app), "test.owner", PASSWORD, "owner_admin").status_code == 401
        assert _login(TestClient(app), "test.owner", new_password, "owner_admin").status_code == 200


def test_drivers_cannot_touch_each_others_records():
    with TestClient(app) as owner:
        _setup(owner)
        drivers = []
        for name in ("driver.one", "driver.two"):
            client = TestClient(app)
            owner.post("/api/v1/auth/register", json={"full_name": "A Driver", "username": name,
                                                      "password": PASSWORD, "role": "driver"})
            assert _login(client, name, PASSWORD, "driver").status_code == 200
            drivers.append(client)
        first, second = drivers
        alert = first.post("/api/v1/emergency/alerts/manual-sos").json()
        alert_id = alert.get("alert_id") or alert["alert"]["alert_id"]
        assert second.get("/api/v1/emergency/alerts").json()["items"] == []
        assert second.post(f"/api/v1/emergency/alerts/{alert_id}/cancel").status_code == 404
        session = first.post("/api/v1/driver-safety/sessions").json()
        session_id = session.get("session_id") or session["session"]["session_id"]
        assert second.post(f"/api/v1/driver-safety/sessions/{session_id}/stop").status_code == 404


def test_restore_does_not_revive_logged_out_sessions():
    with TestClient(app) as owner:
        _setup(owner)
        other = TestClient(app)
        _login(other, "test.owner", PASSWORD, "owner_admin")
        token = other.cookies["rr_session"]
        name = owner.post("/api/v1/admin-tools/backups").json()["backup"]["filename"]
        archive = owner.get(f"/api/v1/admin-tools/backups/{name}").content
        other.post("/api/v1/auth/logout")
        restored = owner.post("/api/v1/admin-tools/backups/restore", data={"password": PASSWORD},
                              files={"file": ("backup.zip", archive, "application/zip")})
        assert restored.status_code == 200
        assert TestClient(app, cookies={"rr_session": token}).get("/api/v1/auth/me").status_code == 401
        assert owner.get("/api/v1/auth/me").status_code == 200
