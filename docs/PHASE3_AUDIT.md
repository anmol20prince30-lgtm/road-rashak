# Phase 3 Audit — Authentication and User Management (13 December 2026)

**Result: PARTIAL.** Listed problems are fixed; the open items below remain.

## Verified
| Requirement | Status |
|---|---|
| First-run Owner Admin setup (only once) | Pass |
| Password hashing (PBKDF2-SHA256, 310,000 rounds, per-user salt) | Pass |
| Password validation | Pass after fix |
| Driver registration; Police registration and approval | Pass |
| Role-based authorization on API routes | Pass |
| Drivers limited to their own alerts and safety sessions | Pass |
| Session creation, 12 hour expiry, logout | Pass |
| HttpOnly, SameSite=Strict cookie; only token hashes stored | Pass |
| `Secure` cookie flag | Opt-in (`ROADRAKSHAK_COOKIE_SECURE=1`); the local demo uses HTTP |

## Fixed
- Restoring a backup revived sessions that had been logged out.
- No limit on wrong passwords. Five failures now lock that username for 60 seconds.
- A password of 12 spaces was accepted.
- Unknown usernames answered faster than wrong passwords.
- The dashboard stayed open after a session expired.
- Lost demo passwords could not be recovered. Owner Admin can now issue new ones.

## Open items
| Severity | Item |
|---|---|
| Medium | No way to disable an approved Police or Driver account. |
| Medium | No password change or Owner Admin password recovery. |
| Low | The login lock is in memory and resets when the server restarts; it can also be used to lock a known username for 60 seconds. |
| Low | Driver registration is open to anyone who can reach the local server. |
