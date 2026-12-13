# Phase 7 Audit — Integration and Admin Command Centre

**Audited working branch:** feature/software-hackathon-mvp  
**Code snapshot:** 25db90a7d00dee8bc91c763a02f41686548de653  
**Result: PARTIAL — core local admin workflows exist; production integrations and laptop QA remain out of scope.**

## Verified implementation

- Admin Tools router is registered by the FastAPI application.
- Owner Admin-only overview combines user, traffic, Driver Safety and emergency summaries.
- CSV export includes operational metadata and excludes password hashes.
- Print/PDF is browser print-to-PDF, not a server-generated PDF.
- Demo-data reset requires the current Owner Admin password and creates a pre-reset safety backup.
- ZIP backup includes SQLite data and uploaded traffic files.
- Restore validates archive paths, symlinks, entry count, upload/unpacked sizes, SQLite integrity and required tables.
- Restore checks the current password against the live signed-in Owner Admin, confirms the same Owner Admin identity exists in the backup, and carries the current PBKDF2 password hash into the restored database. Restoring an older backup therefore does not roll the Admin password back.
- Restore clears restored auth sessions and Driver Safety in-memory state, recreates the authentication schema/migrations and issues a fresh Owner Admin session.
- Admin can disable/enable active Traffic Police accounts; disable revokes existing sessions.
- Authenticated users can change passwords; existing sessions are revoked and the current session is renewed.
- Login failures persist in SQLite and use progressive lockout from 60 seconds up to 15 minutes.
- Retention covers traffic uploads and event metadata. Webcam snapshots are not stored.
- Daily backup is attempted during application startup; there is no always-running scheduler.

## Remaining limitations and verification

1. Daily backups are startup-triggered, not scheduled at a fixed time. The UI/docs must describe this accurately.
2. Print-to-PDF depends on the user's browser and print dialog.
3. Restore, file permissions, retention deletion and print output still need manual Windows verification.
4. Additional negative tests for malformed archives, size limits and restore rollback would further strengthen the backup subsystem.
5. No external cloud storage is configured. Backups are local ZIP archives and must be copied off-device manually for disaster recovery.

## Phase 7 exit status

**Core local Admin Command Centre: implemented.**  
**Password-change-compatible restore: implemented with automated regression coverage.**  
**Real cloud backup/restore and scheduled background backup: not implemented.**  
**Target-laptop QA: pending.**
