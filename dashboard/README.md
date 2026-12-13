# Road Rakshak Dashboard

The dashboard is a self-contained Vanilla HTML, CSS and JavaScript application served from the same local origin as FastAPI.

## Run the application

Do not open dashboard/index.html directly for authenticated use. Start FastAPI so the interface can call the local APIs.

From the repository root in Windows PowerShell:

```powershell
cd backend
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ in Google Chrome.

## First-run account setup

1. Create the single Owner Admin account with a strong password of at least 12 characters.
2. Setup creates demo accounts demo.police and demo.driver.
3. Randomly generated demo passwords are shown once. Save them before leaving the setup screen.
4. The Owner Admin is signed in automatically.
5. Use quick demo-login buttons in the current browser session, or enter saved credentials manually later.

Passwords are hashed with PBKDF2-HMAC-SHA256. Login sessions use an HttpOnly, SameSite=Strict cookie and expire after 12 hours. Demo credentials are random, are not hardcoded in source control and are not stored in plaintext in SQLite.

## Roles

- Owner Admin: first-run setup, user list and Police registration approval/rejection.
- Driver: self-registration activates immediately and can use the Driver Safety workspace.
- Owner Admin: can access both Traffic Monitoring and Driver Safety workspaces.
- Traffic Police: registration requires Owner Admin approval; approved accounts can use Traffic Monitoring.

## Phase 4 — AI Traffic Monitoring

Owner Admin and approved Traffic Police accounts can use the Traffic Monitoring workspace.

- Upload a local MP4, MOV, AVI, MKV or WebM video (maximum 40 MB).
- Preview uploaded videos in the browser.
- Two short, compressed synthetic MP4 samples are included under dashboard/assets/samples. They are generated visuals, not real road footage.
- Process clips locally on the CPU using OpenCV and sampled frames.
- Configure expected lane direction, density thresholds and sampling interval.
- Review candidate events and approve/reject them.
- Add clearly labelled simulated fallback scenarios for helmet violation, triple riding, wrong-side driving and high density.

### Detection limits

- Without an optional ONNX model, OpenCV background subtraction estimates moving image regions only. It does not identify vehicles, people, helmets or riders.
- A compatible ONNX object model can be configured; see models/README.md.
- Wrong-way candidates require a semantic vehicle model and are based on simple centre tracking plus the configured expected direction.
- Helmet and triple-riding candidates require specialist model classes named no_helmet and triple_riding.
- The demo scenario controls create simulated events, never AI detections.
- See the Model Status panel in the workspace to see which processing mode is active.

## Phase 5 — Driver Safety

Driver accounts and Owner Admin can open the Driver Safety workspace.

- Webcam permission is requested only after the user presses Start Camera. Stop ends the browser media tracks and closes the local session.
- The browser downsizes frames to a small JPEG and sends them to the local FastAPI process. Frames are decoded in memory and discarded; no webcam image is written to disk.
- The user must click Calibrate while sitting centred and facing the camera.
- OpenCV Haar cascades provide experimental face visibility, eye-region visibility and face-position-shift cues. Eye visibility loss is not proof of closed eyes or drowsiness; face-position shift is not gaze tracking.
- The app can show visual and simple sound alerts, records event metadata, and lets the user acknowledge events.
- Alcohol status is simulation-only. No MQ-3 sensor, breath measurement or alcohol-detection hardware is connected.
- This is a stationary hackathon demonstration only. Do not use it while driving and do not treat it as a certified driver-monitoring system.

The target Windows 10 / 4 GB RAM laptop and actual webcam still need manual verification.

## Phase 6 — Emergency Response

Driver and Owner Admin accounts can raise a manual SOS or start a simulated impact scenario. Traffic Police and Owner Admin can view the response queue and dispatch, cancel or resolve alerts.

- Manual SOS immediately creates an open demo alert.
- A simulated impact alert starts in \`awaiting_confirmation\`. The backend enforces a 10-second cancellation window; a Driver can cancel during that window. If the alert remains pending after the deadline, it is automatically confirmed the next time the alert list is refreshed or queried.
- Police/Admin can dispatch an open alert, cancel an open/dispatched alert, or resolve an open/dispatched alert.
- Each change is stored in the local SQLite action history.
- The map, zones, destination, route distance, ETA and ambulance marker are fictional offline demonstration data. No real GPS, hospital, ambulance, traffic signal or emergency service is connected.

This is a demonstration workflow only. Do not use it to contact or coordinate a real emergency response.

## Phase 7 — Integration & Admin Tools

The Owner Admin workspace includes a local Command Centre summary across Traffic Monitoring, Driver Safety and Emergency Response, plus recent activity.

- Download operational records as CSV or open a printable report and use the browser's Print → Save as PDF.
- Demo-data reset requires the current Owner Admin password. It creates a safety backup first and clears module records plus uploaded traffic clips, while preserving user accounts, login sessions and module settings.
- Manual ZIP backups include the SQLite database and uploaded traffic video files. Restore validates the archive, SQLite integrity and the currently signed-in Owner Admin identity/password. A pre-restore safety backup is created, and the Admin session is renewed after restore.
- The application attempts one daily backup on startup and rotates old backups according to the configured retention count. Backup files are stored locally under \`backend/data/backups\` unless \`ROADRAKSHAK_BACKUP_DIR\` is configured.
- Retention settings control uploaded traffic clips, event metadata and backup count. The optional webcam blur affects only the on-screen Driver Safety preview; frames sent for analysis remain unblurred and are not stored.
- Driver Safety does not save image snapshots, so no snapshot archive is retained.

Backups contain sensitive local operational data. Keep the backup folder private and copy it to a secure location for off-device protection.

## Design and runtime rules

- Pure CSS; no Bootstrap, Tailwind, React or external fonts.
- Local assets only; no CDN, remote map tile or remote API.
- Camera does not start from the landing page. Driver monitoring requests permission only after explicit user action.
- Sample metrics, simulated events and actual model candidates must remain visibly distinct.
- Google Chrome on Windows 10 is the primary target.

## Files

- dashboard/index.html
- dashboard/assets/css/styles.css
- dashboard/assets/js/app.js
- dashboard/assets/samples/sample-lane.mp4
- dashboard/assets/samples/sample-intersection.mp4
