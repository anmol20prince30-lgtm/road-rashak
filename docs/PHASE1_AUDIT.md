# Phase 1 Audit — Repository and Foundation (13 December 2026)

Baseline commit: `841369f` on `feature/software-hackathon-mvp`. **Result: PARTIAL** until Windows CI and the target-laptop checks have run.

## Fixed
- Event API (`/api/v1/events`) accepted anonymous reads and writes. Writing now needs Owner Admin; reading needs Owner Admin or Police.
- Tests could use the real database, upload and backup folders. `tests/conftest.py` now isolates them.
- Backup and restore left SQLite connections open (a Windows file-lock failure; Phase 7 code, fixed as a dependency of running on the target OS).
- CI covered only Ubuntu and Python 3.12; it now also covers Windows and Python 3.11.
- `.bat` checkout line endings, `.gitignore` and `.env.example`.

## Verified locally (Linux only)
26 tests passed on Python 3.11 and 3.13; server startup smoke check; JavaScript syntax check. The Windows lock failure was reproduced by simulation, not on Windows.

## Open items
| Severity | Item |
|---|---|
| Medium | Foreign keys are enabled only in the auth and admin modules; SQLite connection helpers are duplicated across five files. |
| Medium | Dependencies use version ranges with no lock file. |
| Medium | No schema version or migration path. |
| Low | Docker image serves the API only (no dashboard). Docker is not part of the demo. |
| Low | `/docs` loads Swagger assets from a CDN, so it needs internet. |
| Low | No LICENSE file; `/healthz` does not check the database. |
| Low | `contracts/event.schema.json` requires `schema_version` and `payload`; the API supplies defaults. |

## Still to run
- [ ] GitHub Actions on Windows and Ubuntu after push.
- [ ] Fresh launch with `run_road_rakshak.bat` on the Windows 10 / 4 GB laptop.
- [ ] Create a backup from Admin Tools on that laptop.
