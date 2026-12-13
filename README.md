# Road Rakshak

**Detect. Protect. Respond.**

Road Rakshak is a software-first road-safety prototype being prepared for a hackathon submission on **20 December 2026**. The submission build is scoped to three connected modules: AI Traffic Monitoring, Driver Safety and Emergency Response.

> **Current status (13 December 2026):** Phases 1–7 core implementation is on `feature/software-hackathon-mvp`. Phase 8 preparation is underway: a Windows launcher, final QA checklist, demo runbook, English pitch deck and project report have been prepared. The actual Windows 10 / 4 GB RAM laptop checks, genuine application screenshots and final review remain pending.

## Hackathon scope

### 1. AI Traffic Monitoring
- Recorded traffic video upload and preloaded sample videos.
- Local video upload/playback and CPU-based OpenCV frame sampling.
- Optional ONNX object-model inference; without model weights the app estimates moving regions only.
- Wrong-way candidates require a semantic vehicle model; helmet and triple-riding need specialist classes.
- Low/medium/high traffic-density indicators with configurable thresholds.
- Uncertain candidates go to a human-review queue.

### 2. Driver Safety
- Local webcam monitoring with explicit start/stop controls.
- Face visibility and calibration guidance.
- Experimental Haar-cascade face visibility, eye-region visibility and face-position-shift cues. Multi-face frames are treated as ambiguous and monitoring pauses rather than selecting the largest face. These are not eye-closure, gaze or medical-grade drowsiness detection.
- Webcam monitoring pauses when the browser tab is hidden; emergency queue refreshes when the tab becomes visible again. Background notifications are not guaranteed.
- Three-level warnings and local event history.
- Alcohol detection is software simulation only in this submission.

### 3. Emergency Response
- Manual SOS and simulated impact-based crash event.
- Ten-second cancellation window for simulated automatic crash alerts.
- Fictional offline map with simulated coordinates and ambulance route.
- Police demo controls to dispatch, cancel or resolve a simulated incident.

### 4. Integration & Admin Tools
- Owner Admin Command Centre overview for user, traffic, Driver Safety and Emergency Response records.
- CSV export and browser print-to-PDF summary.
- Password-confirmed demo-data reset with a pre-reset safety backup; accounts and module settings are preserved.
- ZIP backup/restore for the SQLite database and uploaded traffic clips; restore preserves the current Owner Admin password when restoring an older backup.
- Owner Admin can disable/enable approved Traffic Police accounts; disabling revokes their active sessions.
- Authenticated users can change passwords; old sessions are revoked and the current session is renewed.
- SQLite-backed progressive login throttling starts at 60 seconds and caps at 15 minutes.
- Daily backup attempt on application startup, configurable backup rotation and traffic-upload/event-metadata retention.
- Optional blur of the on-screen webcam preview; source frames are still processed locally and never saved.

## What is real and what is simulated

- The existing event API and SQLite persistence are implemented as a starter. The event API requires a signed-in session: Owner Admin to write, Owner Admin or Police to read.
- Phase 4 adds authenticated traffic-video upload (40 MB limit), two synthetic offline sample clips, OpenCV CPU processing, configurable lane direction/density settings, candidate review and clearly labelled demo scenarios.
- Phase 3 adds first-run Owner Admin setup, PBKDF2 password hashing, random one-time demo credentials, database-backed sessions, driver registration, Police approval and role-protected user management.
- Phase 7 adds integrated operational summaries, CSV/printable reports, demo-data reset, local ZIP backup/restore and configurable retention.
- Driver Safety does not save camera snapshots. Backup archives include SQLite data and uploaded traffic clips, but not optional ONNX model weights.
- AI detections will be treated as experimental candidates and must be reviewed before any enforcement decision.
- No semantic ONNX traffic model is bundled by default. See [optional model setup](models/README.md); never interpret the default motion fallback as vehicle or violation detection.
- Predefined scenarios are **simulated demo events**, not AI detections.
- Alcohol readings, GPS coordinates and ambulance movement are simulated.
- No real ambulance service, emergency number, public traffic signal, eChallan or government system is connected.
- This submission does not include physical hardware. ESP32, MPU6050, MQ-3, physical SOS/buzzer and GPS integration are deferred until after selection.

## Technology direction

- **Backend:** FastAPI + Python
- **Frontend:** Vanilla HTML, CSS and JavaScript
- **Database:** SQLite
- **AI:** Lightweight local CPU models and OpenCV-based processing where feasible
- **Target:** Windows 10, 4 GB RAM, Google Chrome
- **Runtime:** Offline-first; no cloud API, remote map tiles, CDN or internet connection required for the demo

## Repository structure

```text
road-rashak/
├── backend/                  # FastAPI API, database and tests
├── dashboard/                # Vanilla HTML/CSS/JS frontend
├── contracts/                 # Shared event schema and sample payloads
├── docs/                     # Architecture, safety and phased plan
├── firmware/                 # Future hardware reference; not in this submission
└── .github/workflows/        # CI checks
```

See [Hackathon Phase Plan](docs/HACKATHON_PHASE_PLAN.md), [Final QA Checklist](docs/FINAL_QA_CHECKLIST.md), [Hackathon Demo Runbook](docs/HACKATHON_DEMO_RUNBOOK.md), [Architecture](docs/ARCHITECTURE.md), [AI and Data](docs/AI_AND_DATA.md), [Hardware and BOM](docs/HARDWARE_AND_BOM.md), [MVP Roadmap](docs/MVP_ROADMAP.md), [Phase 1 Audit](docs/PHASE1_AUDIT.md), [Phase 3 Audit](docs/PHASE3_AUDIT.md), [Phase 4 Audit](docs/PHASE4_AUDIT.md), [Phase 5 Audit](docs/PHASE5_AUDIT.md), [Phase 6 Audit](docs/PHASE6_AUDIT.md), [Phase 7 Audit](docs/PHASE7_AUDIT.md), [Remaining Gaps Tracker](docs/REMAINING_GAPS_AND_COMPLETION_TRACKER.md), [Real-world AI Validation and Licensing](docs/REAL_WORLD_AI_VALIDATION_AND_LICENSING.md), [4 GB Laptop Performance Test](docs/LOW_RESOURCE_PERFORMANCE_TEST.md), [optional traffic model](models/README.md), and [Safety and Integration](docs/SAFETY_AND_INTEGRATION.md).

## Current backend quick start

Requires Python 3.11 or later. For the easiest Windows setup, run `run_road_rakshak.bat` from the repository root. On first launch it creates `backend\.venv` and installs the backend dependencies (internet is required for this one-time installation). On later launches it reuses the environment and starts the local server. Open http://127.0.0.1:8000/ in Chrome. Press Ctrl+C in the launcher window to stop the server.

Manual PowerShell setup is also available:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open the application at http://127.0.0.1:8000/ . On first launch, create the Owner Admin account and save the two generated demo-account passwords shown once. The API documentation is at http://127.0.0.1:8000/docs.

Run the current backend tests:

```powershell
cd backend
pytest -q
```

Tests use temporary folders and do not touch your local data. The optional Docker setup serves the API only, without the dashboard.

The app will use a local SQLite file by default. Set ROADRAKSHAK_DB_PATH to use a different path.

## Safety, privacy and honest-demo rules

- A model output is a candidate, not proof of a legal violation.
- Low-confidence events must be marked for review.
- Do not infer legal speed from uncalibrated pixel movement.
- Do not connect a DIY system to public traffic signals or issue green-light commands.
- Do not dispatch real emergency services from the hackathon prototype.
- MQ-3 is not a certified or legally reliable breathalyser.
- Webcam processing must remain local and must not start until the user permits it.
- Keep simulated data, model output and human-reviewed events distinguishable.
- Clearly disclose limitations, false-positive risk and the non-certified nature of all prototype safety indicators.

## Development workflow

Work on feature/software-hackathon-mvp and keep main unchanged until the phase is reviewed. Complete and test one phase before moving to the next. The submission package will include the working prototype, GitHub source, English presentation and project report.

**Repository:** https://github.com/anmol20prince30-lgtm/road-rashak
