# Phase 7 Audit: Integration and Admin Command Centre

Audit date: 13 December 2026. Branch: `feature/software-hackathon-mvp`.

**Overall result: PASS with limitations** (tested on Linux, and by CI on Windows; not on the 4 GB laptop).

## Requirements

| Requirement | Status | Where (`admin_tools.py`) | Notes |
|---|---|---|---|
| Combined statistics and recent activity | PASS | `_overview` | Latest 12 records. |
| CSV export | PASS | `_csv_export` | |
| Printable report | PASS | `printAdminPdf` | Browser print, save as PDF. |
| Demo reset | PASS | `reset_demo_data` | Needs the password; makes a backup first. |
| Backup and restore | PARTIAL | `_create_backup`, `restore_backup` | Restore is limited to a 128 MB ZIP, 300 MB unpacked. |
| ZIP validation | PASS | `_validate_backup_archive` | Unsafe paths, links, size and damaged files. |
| Integrity check | PASS | `_validate_database_snapshot` | Columns are not checked individually. |
| Session renewal after restore | PASS | `restore_backup` | The current Owner Admin password is kept. Other accounts return to the backup's passwords. |
| Account controls | PASS | `auth.py` | Police accounts can be disabled or enabled; users can change their password. |
| Retention | PASS | `_apply_retention_policy` | |
| Privacy settings | PASS | settings routes | Preview blur is visual only. |
| Role-based permissions | PASS | `require_owner_admin` | |
| Backup storage protection | PARTIAL | | Owner-only download. ZIP files are not encrypted. |
| Cross-module integration | PASS | | |

## Findings and fixes

| Severity | Finding | Fix |
|---|---|---|
| High | Retention deleted alerts that were still open. | Only resolved or cancelled alerts are deleted. |
| High | Shortening retention deleted records with no backup. | A backup is made first. |
| High | At startup, old records were deleted even if the daily backup failed. | Retention is skipped in that case. |
| Medium | CSV cells starting with `=` ran as spreadsheet formulas. | They are prefixed with `'`. |
| Medium | Reset and restore were allowed while a video was processing. | Refused until processing ends. |
| Medium | A damaged ZIP caused a server error (500). | Rejected with a clear message. |
| Medium | An interrupted backup could leave a broken ZIP. | Written under a temporary name first. |
| Medium | A backup too large to restore looked normal. | It is now marked. |
| Low | Backups stored sign-in records. | Removed from the copy. |
| Low | Excel could garble Hindi text and dashes. | CSV starts with a byte-order mark. |
| Low | Panels stayed old after restore. | All are reloaded. |

## Still open

- Medium: backup ZIPs are unencrypted and hold password hashes and videos. Keep them private.
- Medium: large video collections exceed the restore limit. Copy `backend/data` by hand in that case.
- Low: the daily backup runs only when the app starts.
- No cloud or off-device backup is configured. Copy backup ZIPs elsewhere yourself.
- Low: rotation keeps the newest N backups of any kind, including manual ones.
- Low: reset asks for the password but has no second confirmation.

## Tests run

- `pytest`: 63 passed, including 11 new cases in `tests/test_emergency_admin.py` (all 11 fail on the previous code).
- `node --check dashboard/assets/js/app.js`: passed.
- Route permission check for signed-out, Driver, Police and Owner Admin.
- Full browser run of all modules: 31 of 31 steps passed.
- Browser checks for duplicate SOS, zone, closed-alert text, countdown cancel and lost connection.

## Manual checks on the laptop

1. Press Manual SOS twice. Only one alert should appear.
2. Start an impact demo and let the countdown finish. Sign in as Police, dispatch, then resolve.
3. As Owner Admin, export CSV and open it in Excel.
4. Print the report and save it as PDF.
5. Create a backup, add an alert, restore the backup. The new alert should be gone.
