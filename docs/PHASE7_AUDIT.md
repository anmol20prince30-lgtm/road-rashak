# Phase 7 Audit — Integration and Admin Command Centre

**Audited branch:** `feature/software-hackathon-mvp`  
**Audited commit:** `cc90f144113592804533c1b79826a62a7ca15ad1`  
**Audit scope:** admin router, SQLite reporting, backups, restore, retention, permissions and tests.

## Result: PARTIAL — admin workflows exist; restore recovery and laptop checks need improvement

### Verified implementation

- Admin Tools router is registered by the FastAPI application.
- Owner Admin-only overview combines user, traffic, Driver Safety and emergency summaries.
- CSV export includes operational metadata and excludes password hashes.
- Print/PDF is browser print-to-PDF, not a server-generated PDF.
- Demo-data reset requires current Owner Admin password and creates a pre-reset backup.
- ZIP backup includes the SQLite database and uploaded traffic files.
- Restore validates ZIP member paths, symlinks, entry count, upload/unpacked sizes, database integrity and required tables.
- Restore clears restored auth sessions, clears in-memory Driver Safety session state, and issues a renewed Owner Admin session.
- Retention covers traffic uploads and event metadata. Webcam snapshots are not stored.
- Daily backup is attempted during application startup; there is no always-running scheduler.

### Findings

1. **Restore credential coupling:** restore verifies the current password against both the live database and the backup's old password hash. A legitimate password change after the backup can therefore make the old backup unrestorable. The restore flow should preserve the currently authenticated Owner Admin credential after checking that the backup belongs to the same Owner Admin identity.
2. Daily backups are startup-triggered, not scheduled at a fixed time. UI/docs must describe this accurately.
3. Print-to-PDF depends on the user's browser and print dialog.
4. Backup/restore, file permissions, retention deletion and print output still need manual Windows verification.
5. Automated tests cover overview/export, settings, reset and a basic backup/restore round trip. More negative tests for malformed archives, size limits and restore rollback are desirable.

### Phase 7 exit status

**Core local admin prototype: implemented.**  
**Password-change-compatible recovery: pending.**  
**Target-laptop QA: pending.**

