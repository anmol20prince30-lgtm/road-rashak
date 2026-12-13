import pytest

from app import auth


@pytest.fixture(autouse=True)
def isolated_runtime_storage(tmp_path, monkeypatch):
    """Keep every test away from the developer's real database, uploads and backups."""
    monkeypatch.setenv("ROADRAKSHAK_DB_PATH", str(tmp_path / "isolated.db"))
    monkeypatch.setenv("ROADRAKSHAK_TRAFFIC_UPLOAD_DIR", str(tmp_path / "isolated_uploads"))
    monkeypatch.setenv("ROADRAKSHAK_BACKUP_DIR", str(tmp_path / "isolated_backups"))
    for name in ("ROADRAKSHAK_TRAFFIC_MODEL", "ROADRAKSHAK_TRAFFIC_LABELS", "ROADRAKSHAK_COOKIE_SECURE"):
        monkeypatch.delenv(name, raising=False)
    auth.FAILED_LOGINS.clear()
