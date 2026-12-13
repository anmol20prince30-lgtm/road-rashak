from __future__ import annotations

import base64
import hashlib
import hmac
import os
import re
import secrets
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Literal
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict, Field, ValidationInfo, field_validator

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])
SESSION_COOKIE = "rr_session"
SESSION_HOURS = 12
PBKDF2_ITERATIONS = 310_000
USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_.-]{3,32}$")
MAX_LOGIN_FAILURES = 5
LOGIN_LOCK_SECONDS = 60
MAX_LOGIN_LOCK_SECONDS = 15 * 60
# Deprecated compatibility placeholder; login enforcement is stored in SQLite.
FAILED_LOGINS: dict[str, tuple[int, float]] = {}


def _db_path() -> Path:
    default = Path(__file__).resolve().parents[1] / "data" / "road_rakshak.db"
    return Path(os.getenv("ROADRAKSHAK_DB_PATH", str(default)))


@contextmanager
def _database():
    path = _db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialise_auth_database() -> None:
    with _database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('owner_admin','traffic_police','driver')),
                status TEXT NOT NULL CHECK(status IN ('active','pending','rejected')),
                is_demo INTEGER NOT NULL DEFAULT 0,
                is_disabled INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                approved_at TEXT,
                approved_by TEXT,
                FOREIGN KEY(approved_by) REFERENCES users(user_id)
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS auth_sessions (
                token_hash TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_sessions_expiry ON auth_sessions(expires_at)")
        user_columns = {row["name"] for row in connection.execute("PRAGMA table_info(users)")}
        if "is_disabled" not in user_columns:
            connection.execute("ALTER TABLE users ADD COLUMN is_disabled INTEGER NOT NULL DEFAULT 0")
        connection.execute("""
            CREATE TABLE IF NOT EXISTS auth_login_attempts (
                username TEXT PRIMARY KEY COLLATE NOCASE,
                failures INTEGER NOT NULL DEFAULT 0,
                lock_level INTEGER NOT NULL DEFAULT 0,
                locked_until REAL NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_users_role_status ON users(role,status)")
        connection.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_single_owner_admin ON users(role) WHERE role='owner_admin'")


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    salt_text = base64.urlsafe_b64encode(salt).decode("ascii")
    digest_text = base64.urlsafe_b64encode(digest).decode("ascii")
    return f"pbkdf2_sha256\x24{PBKDF2_ITERATIONS}\x24{salt_text}\x24{digest_text}"


def _verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, rounds, salt_text, digest_text = stored.split("$", 3)
        if algorithm != "pbkdf2_sha256":
            return False
        salt = base64.urlsafe_b64decode(salt_text.encode("ascii"))
        expected = base64.urlsafe_b64decode(digest_text.encode("ascii"))
        actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, int(rounds))
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        return False


# Checked when the username does not exist, so both failures take the same time.
_DUMMY_HASH = _hash_password(secrets.token_urlsafe(16))


def _reject_weak_password(password: str, info: ValidationInfo) -> str:
    username = str(info.data.get("username", "")).strip().lower()
    if not password.strip() or len(set(password)) < 4 or password.strip().lower() == username:
        raise ValueError("Password is too easy to guess. Mix different characters and do not reuse the username.")
    return password


def _username(value: str) -> str:
    cleaned = value.strip().lower()
    if not USERNAME_PATTERN.fullmatch(cleaned):
        raise HTTPException(
            status_code=422,
            detail="Username must be 3–32 characters using letters, numbers, dot, underscore or hyphen.",
        )
    return cleaned


def _safe_user(row: sqlite3.Row) -> dict:
    return {
        "user_id": row["user_id"],
        "full_name": row["full_name"],
        "username": row["username"],
        "role": row["role"],
        "status": row["status"],
        "is_demo": bool(row["is_demo"]),
        "is_disabled": bool(row["is_disabled"]) if "is_disabled" in row.keys() else False,
        "created_at": row["created_at"],
    }


def _owner_exists(connection: sqlite3.Connection) -> bool:
    return connection.execute(
        "SELECT 1 FROM users WHERE role='owner_admin' AND status='active' LIMIT 1"
    ).fetchone() is not None


def get_current_user(request: Request) -> dict:
    token = request.cookies.get(SESSION_COOKIE)
    if not token:
        raise HTTPException(status_code=401, detail="Authentication required")
    digest = hashlib.sha256(token.encode("utf-8")).hexdigest()
    with _database() as connection:
        row = connection.execute("""
            SELECT u.user_id,u.full_name,u.username,u.role,u.status,u.is_demo,u.is_disabled,u.created_at
            FROM auth_sessions s JOIN users u ON u.user_id=s.user_id
            WHERE s.token_hash=? AND s.expires_at>? AND u.status='active' AND u.is_disabled=0
        """, (digest, _now().isoformat())).fetchone()
    if row is None:
        raise HTTPException(status_code=401, detail="Session expired or invalid")
    return _safe_user(row)


def require_owner_admin(user: dict = Depends(get_current_user)) -> dict:
    if user["role"] != "owner_admin":
        raise HTTPException(status_code=403, detail="Owner Admin access required")
    return user


def _login_lock_remaining(username: str) -> int:
    now = time.time()
    with _database() as connection:
        row = connection.execute(
            "SELECT locked_until FROM auth_login_attempts WHERE username=? COLLATE NOCASE",
            (username,),
        ).fetchone()
    return max(0, int(row["locked_until"] - now) + 1) if row and row["locked_until"] > now else 0


def _record_login_failure(username: str) -> int:
    now = time.time()
    with _database() as connection:
        row = connection.execute(
            "SELECT failures,lock_level,locked_until FROM auth_login_attempts "
            "WHERE username=? COLLATE NOCASE", (username,)
        ).fetchone()
        if row and row["locked_until"] > now:
            return max(1, int(row["locked_until"] - now) + 1)
        failures = (row["failures"] if row else 0) + 1
        lock_level = row["lock_level"] if row else 0
        locked_until = 0.0
        if failures >= MAX_LOGIN_FAILURES:
            lock_level += 1
            duration = min(LOGIN_LOCK_SECONDS * (2 ** (lock_level - 1)), MAX_LOGIN_LOCK_SECONDS)
            locked_until = now + duration
            failures = 0
        connection.execute("""
            INSERT INTO auth_login_attempts(username,failures,lock_level,locked_until,updated_at)
            VALUES(?,?,?,?,?)
            ON CONFLICT(username) DO UPDATE SET failures=excluded.failures,
                lock_level=excluded.lock_level,locked_until=excluded.locked_until,
                updated_at=excluded.updated_at
        """, (username, failures, lock_level, locked_until, _now().isoformat()))
        connection.execute("DELETE FROM auth_login_attempts WHERE updated_at<?",
                           ((_now() - timedelta(days=30)).isoformat(),))
    return max(0, int(locked_until - now) + 1) if locked_until else 0


def _clear_login_failures(username: str) -> None:
    with _database() as connection:
        connection.execute("DELETE FROM auth_login_attempts WHERE username=? COLLATE NOCASE", (username,))


def _create_session(response: Response, user_id: str) -> None:
    token = secrets.token_urlsafe(32)
    now = _now()
    expiry = now + timedelta(hours=SESSION_HOURS)
    digest = hashlib.sha256(token.encode("utf-8")).hexdigest()
    with _database() as connection:
        connection.execute(
            "INSERT INTO auth_sessions(token_hash,user_id,created_at,expires_at) VALUES(?,?,?,?)",
            (digest, user_id, now.isoformat(), expiry.isoformat()),
        )
        connection.execute("DELETE FROM auth_sessions WHERE expires_at<=?", (now.isoformat(),))
    response.set_cookie(
        key=SESSION_COOKIE,
        value=token,
        httponly=True,
        secure=os.getenv("ROADRAKSHAK_COOKIE_SECURE", "0") == "1",
        samesite="strict",
        max_age=SESSION_HOURS * 3600,
        path="/",
    )


class OwnerAdminSetup(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: str = Field(min_length=2, max_length=80)
    username: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=12, max_length=128)

    @field_validator("full_name", mode="before")
    @classmethod
    def clean_name(cls, value: str) -> str:
        if not isinstance(value, str):
            return value
        return " ".join(value.split())

    _strong = field_validator("password")(_reject_weak_password)


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: str = Field(min_length=2, max_length=80)
    username: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=12, max_length=128)
    role: Literal["driver", "traffic_police"]

    @field_validator("full_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        return " ".join(value.split())

    _strong = field_validator("password")(_reject_weak_password)


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=1, max_length=128)
    role: Literal["owner_admin", "traffic_police", "driver"]


class ChangePasswordRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=12, max_length=128)

    @field_validator("new_password")
    @classmethod
    def validate_new_password(cls, value: str) -> str:
        if not value.strip() or len(set(value) - {" "}) < 4:
            raise ValueError("Password is too easy to guess. Mix different characters.")
        return value


@router.get("/setup-status")
def setup_status() -> dict:
    with _database() as connection:
        ready = _owner_exists(connection)
    return {"setup_required": not ready, "setup_complete": ready}


@router.post("/setup-owner-admin", status_code=201)
def setup_owner_admin(data: OwnerAdminSetup, response: Response) -> dict:
    username = _username(data.username)
    now = _now().isoformat()
    admin_id = str(uuid4())
    demos = [
        {"user_id": str(uuid4()), "full_name": "Traffic Police Demo", "username": "demo.police",
         "password": secrets.token_urlsafe(15), "role": "traffic_police"},
        {"user_id": str(uuid4()), "full_name": "Driver Demo", "username": "demo.driver",
         "password": secrets.token_urlsafe(15), "role": "driver"},
    ]
    with _database() as connection:
        if _owner_exists(connection):
            raise HTTPException(status_code=409, detail="Owner Admin is already configured")
        try:
            connection.execute("""
                INSERT INTO users(user_id,full_name,username,password_hash,role,status,is_demo,created_at)
                VALUES(?,?,?,?, 'owner_admin','active',0,?)
            """, (admin_id, data.full_name, username, _hash_password(data.password), now))
            for demo in demos:
                connection.execute("""
                    INSERT INTO users(user_id,full_name,username,password_hash,role,status,is_demo,created_at,approved_at,approved_by)
                    VALUES(?,?,?,?,?,'active',1,?,?,?)
                """, (demo["user_id"], demo["full_name"], demo["username"],
                      _hash_password(demo["password"]), demo["role"], now, now, admin_id))
        except sqlite3.IntegrityError as exc:
            raise HTTPException(status_code=409, detail="Username or demo account already exists") from exc
    _create_session(response, admin_id)
    return {
        "message": "Owner Admin configured successfully",
        "user": {"user_id": admin_id, "full_name": data.full_name, "username": username,
                 "role": "owner_admin", "status": "active", "is_demo": False},
        "demo_accounts": [
            {"username": demo["username"], "password": demo["password"], "role": demo["role"],
             "note": "Save these credentials now. Passwords are shown only once."}
            for demo in demos
        ],
    }


@router.post("/register", status_code=201)
def register_user(data: RegisterRequest) -> dict:
    username = _username(data.username)
    now = _now().isoformat()
    user_id = str(uuid4())
    status = "active" if data.role == "driver" else "pending"
    with _database() as connection:
        if not _owner_exists(connection):
            raise HTTPException(status_code=409, detail="Owner Admin setup is required first")
        try:
            connection.execute("""
                INSERT INTO users(user_id,full_name,username,password_hash,role,status,is_demo,created_at)
                VALUES(?,?,?,?,?,?,0,?)
            """, (user_id, data.full_name, username, _hash_password(data.password), data.role, status, now))
        except sqlite3.IntegrityError as exc:
            raise HTTPException(status_code=409, detail="Username is already in use") from exc
        row = connection.execute("SELECT * FROM users WHERE user_id=?", (user_id,)).fetchone()
    message = "Police registration submitted for approval" if status == "pending" else "Driver account created"
    return {"message": message, "user": _safe_user(row)}


@router.post("/login")
def login(data: LoginRequest, response: Response) -> dict:
    username = _username(data.username)
    wait = _login_lock_remaining(username)
    if wait:
        raise HTTPException(status_code=429, detail=f"Too many wrong passwords. Try again in {wait} seconds.",
                            headers={"Retry-After": str(wait)})
    with _database() as connection:
        row = connection.execute("SELECT * FROM users WHERE username=? COLLATE NOCASE", (username,)).fetchone()
    stored = row["password_hash"] if row else _DUMMY_HASH
    if not _verify_password(data.password, stored) or row is None:
        _record_login_failure(username)
        raise HTTPException(status_code=401, detail="Invalid username or password")
    _clear_login_failures(username)
    if row["role"] != data.role:
        raise HTTPException(status_code=403, detail="Selected role does not match this account")
    if row["status"] == "pending":
        raise HTTPException(status_code=403, detail="Police account is awaiting Owner Admin approval")
    if row["status"] != "active":
        raise HTTPException(status_code=403, detail="This account is not active")
    if row["is_disabled"]:
        raise HTTPException(status_code=403, detail="This account has been disabled by the Owner Admin")
    _create_session(response, row["user_id"])
    return {"message": "Login successful", "user": _safe_user(row)}


@router.get("/me")
def who_am_i(user: dict = Depends(get_current_user)) -> dict:
    return {"user": user}


@router.post("/logout")
def logout(request: Request, response: Response) -> dict:
    token = request.cookies.get(SESSION_COOKIE)
    if token:
        digest = hashlib.sha256(token.encode("utf-8")).hexdigest()
        with _database() as connection:
            connection.execute("DELETE FROM auth_sessions WHERE token_hash=?", (digest,))
    response.delete_cookie(key=SESSION_COOKIE, path="/", httponly=True, samesite="strict")
    return {"message": "Logged out"}


@router.get("/admin/users")
def list_users(_: dict = Depends(require_owner_admin)) -> dict:
    with _database() as connection:
        rows = connection.execute("""
            SELECT user_id,full_name,username,role,status,is_demo,is_disabled,created_at
            FROM users ORDER BY created_at DESC
        """).fetchall()
    return {"count": len(rows), "items": [_safe_user(row) for row in rows]}


@router.post("/admin/demo-accounts/reset")
def reset_demo_passwords(_: dict = Depends(require_owner_admin)) -> dict:
    """Issue new demo passwords when the first-run ones were lost. Ends old demo sessions."""
    accounts = []
    with _database() as connection:
        rows = connection.execute(
            "SELECT user_id,username,role FROM users WHERE is_demo=1 ORDER BY role DESC"
        ).fetchall()
        for row in rows:
            password = secrets.token_urlsafe(15)
            connection.execute("UPDATE users SET password_hash=? WHERE user_id=?",
                               (_hash_password(password), row["user_id"]))
            connection.execute("DELETE FROM auth_sessions WHERE user_id=?", (row["user_id"],))
            FAILED_LOGINS.pop(row["username"], None)
            connection.execute("DELETE FROM auth_login_attempts WHERE username=? COLLATE NOCASE", (row["username"],))
            accounts.append({"username": row["username"], "password": password, "role": row["role"]})
    return {"demo_accounts": accounts}


@router.post("/admin/users/{user_id}/approve")
def approve_police_user(user_id: str, admin: dict = Depends(require_owner_admin)) -> dict:
    with _database() as connection:
        cursor = connection.execute("""
            UPDATE users SET status='active',approved_at=?,approved_by=?
            WHERE user_id=? AND role='traffic_police' AND status='pending'
        """, (_now().isoformat(), admin["user_id"], user_id))
        if cursor.rowcount != 1:
            raise HTTPException(status_code=404, detail="Pending Police registration not found")
        row = connection.execute("""
            SELECT user_id,full_name,username,role,status,is_demo,is_disabled,created_at
            FROM users WHERE user_id=?
        """, (user_id,)).fetchone()
    return {"message": "Police account approved", "user": _safe_user(row)}



@router.post("/admin/users/{user_id}/disable")
def disable_police_user(user_id: str, _: dict = Depends(require_owner_admin)) -> dict:
    with _database() as connection:
        cursor = connection.execute(
            "UPDATE users SET is_disabled=1 WHERE user_id=? AND role='traffic_police' "
            "AND status='active' AND is_disabled=0", (user_id,)
        )
        if cursor.rowcount != 1:
            raise HTTPException(status_code=404, detail="Active Traffic Police account not found")
        connection.execute("DELETE FROM auth_sessions WHERE user_id=?", (user_id,))
        row = connection.execute("SELECT * FROM users WHERE user_id=?", (user_id,)).fetchone()
    return {"message": "Traffic Police account disabled and active sessions revoked", "user": _safe_user(row)}


@router.post("/admin/users/{user_id}/enable")
def enable_police_user(user_id: str, _: dict = Depends(require_owner_admin)) -> dict:
    with _database() as connection:
        cursor = connection.execute(
            "UPDATE users SET is_disabled=0 WHERE user_id=? AND role='traffic_police' "
            "AND status='active' AND is_disabled=1", (user_id,)
        )
        if cursor.rowcount != 1:
            raise HTTPException(status_code=404, detail="Disabled Traffic Police account not found")
        row = connection.execute("SELECT * FROM users WHERE user_id=?", (user_id,)).fetchone()
    return {"message": "Traffic Police account enabled", "user": _safe_user(row)}


@router.post("/change-password")
def change_password(data: ChangePasswordRequest, response: Response,
                    user: dict = Depends(get_current_user)) -> dict:
    if data.new_password.strip().lower() == user["username"].lower():
        raise HTTPException(status_code=422, detail="Password must not be the same as the username.")
    with _database() as connection:
        row = connection.execute(
            "SELECT password_hash FROM users WHERE user_id=? AND status='active' AND is_disabled=0",
            (user["user_id"],)
        ).fetchone()
        if row is None or not _verify_password(data.current_password, row["password_hash"]):
            raise HTTPException(status_code=401, detail="Current password is incorrect")
        if _verify_password(data.new_password, row["password_hash"]):
            raise HTTPException(status_code=422, detail="Choose a new password different from the current password")
        connection.execute("UPDATE users SET password_hash=? WHERE user_id=?",
                           (_hash_password(data.new_password), user["user_id"]))
        connection.execute("DELETE FROM auth_sessions WHERE user_id=?", (user["user_id"],))
    _clear_login_failures(user["username"])
    _create_session(response, user["user_id"])
    return {"message": "Password changed successfully. Other sessions have been signed out."}


@router.post("/admin/users/{user_id}/reject")
def reject_police_user(user_id: str, _: dict = Depends(require_owner_admin)) -> dict:
    with _database() as connection:
        cursor = connection.execute("""
            UPDATE users SET status='rejected'
            WHERE user_id=? AND role='traffic_police' AND status='pending'
        """, (user_id,))
        if cursor.rowcount != 1:
            raise HTTPException(status_code=404, detail="Pending Police registration not found")
    return {"message": "Police registration rejected", "user_id": user_id}
