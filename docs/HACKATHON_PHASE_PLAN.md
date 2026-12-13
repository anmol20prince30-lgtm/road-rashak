# Road Rakshak — Hackathon Software MVP Plan

**Tagline:** Detect. Protect. Respond.  
**Submission deadline:** 20 December 2026  
**Target environment:** Windows 10, 4 GB RAM, Google Chrome, Python + VS Code  
**Build mode:** Offline-first software prototype; no hardware purchase before selection.

## Progress tracker — 13 December 2026

- [x] **Phase 1 — Repository audit and foundation:** existing repository inspected; starter API, SQLite event store, tests and documentation preserved; a dedicated feature branch created; software-only scope recorded.
- [x] **Phase 2 — UI/UX implementation:** responsive landing page, three module overview cards, Command Centre visual preview, English/Hindi toggle, mobile navigation, and login/register interface committed.
- [ ] **Phase 2 — Browser verification:** still needs manual Google Chrome testing on the target Windows 10 laptop.
- [x] **Phase 3 — Authentication and database:** single first-run Owner Admin; PBKDF2-HMAC-SHA256 password hashes; random one-time demo credentials; 12-hour HttpOnly sessions; Driver registration; Police approval; Owner Admin Police disable/enable; password change; role-protected user management; persistent progressive login throttling.
- [x] **Phase 3 — Frontend integration:** login/register connected to FastAPI; first-run setup; quick demo login; Admin Police-approval workspace; local dashboard served from FastAPI.
- [x] **Phase 4 — Traffic Monitoring core workflow:** authenticated 40 MB video upload and playback; two compressed synthetic sample clips; OpenCV CPU frame sampling; motion-region fallback; configurable lane direction and density thresholds; candidate queue; approve/reject review; simulated fallback scenarios.
- [x] **Phase 4 — Automated verification:** 12 backend tests pass in GitHub Actions, including actual synthetic MP4 upload, local CPU processing, inline sample playback, review workflow and role restriction. Latest successful run: [GitHub Actions](https://github.com/anmol20prince30-lgtm/road-rashak/actions/runs/49006549939).
- [ ] **Phase 4 — Semantic AI model:** no ONNX weights are bundled by default. Add a compatible local model to enable vehicle class detection; specialist model classes are required for helmet and triple-riding candidates.
- [ ] **Phase 4 — Laptop verification:** run the module on the target Windows 10 / 4 GB RAM laptop and check the sample clips, upload and processing speed.
- [x] **Phase 5 — Driver Safety prototype:** user-controlled webcam session; face-position calibration; low-resolution Haar face/eye visibility cues; timed face-loss, eye-visibility and off-centre-face events; visual/sound alerts; event acknowledgement; clearly simulated alcohol-status workflow. Automated API tests added.
- [ ] **Phase 5 — Target laptop webcam verification:** test camera permission, frame cadence, CPU load, lighting and calibration on the Windows 10 / 4 GB RAM laptop.
- [x] **Phase 6 — Emergency Response prototype:** manual SOS queue; simulated impact event with a server-enforced 10-second cancel window; auto-confirm after timeout; Police/Admin dispatch, cancellation and resolution; action history; fictional offline map and simulated ambulance route. Automated backend workflow tests added.
- [ ] **Phase 6 — Dashboard/manual verification:** verify responsive map, countdown/cancel, Police controls and route animation on the Windows laptop.
- [x] **Phase 7 — Integration & Admin Tools prototype:** Owner Admin Command Centre overview across all three modules; recent activity; CSV export; browser print-to-PDF report; password-confirmed demo-data reset with pre-reset backup; ZIP backup/download/restore that preserves the current Owner Admin password across old backups; daily backup attempt on application startup and configurable rotation; configurable traffic-upload/event retention; optional webcam preview blur. Automated tests cover role protection, settings, reset, export, backup and restore.
- [ ] **Phase 7 — Windows verification:** verify report printing, backup/restore file handling, and cleanup behaviour on the target laptop.
- [ ] **Phase 8 — Target-laptop verification:** run the new launcher on Windows 10, complete docs/FINAL_QA_CHECKLIST.md, follow docs/LOW_RESOURCE_PERFORMANCE_TEST.md, record CPU/RAM and webcam behaviour, test browser workflows, backup/restore and print-to-PDF, and capture genuine application screenshots. No laptop measurements or screenshots are claimed before this is done.
- [ ] **Phase 8 — QA and submission preparation (in progress):** Windows root launcher committed; clean-install instructions, final QA checklist, jury demo runbook, Phase 6–7 audit reports, remaining-gaps tracker, real-world model/licensing checklist and 4 GB laptop benchmark sheet committed; English 12-slide pitch deck and 6-page project report prepared. Actual target-laptop QA, genuine application screenshots and final submission review remain pending.

The landing-page Command Centre values remain illustrative sample data. Default traffic processing without an ONNX model estimates moving image regions only; it does not identify vehicles or safety violations. Driver Safety is an experimental webcam awareness demo: it uses Haar face/eye visibility and face-position cues, not gaze tracking or a validated drowsiness model. Calibration requires visible eye regions; frames with multiple faces are treated as ambiguous and monitoring pauses. When the browser tab is hidden, webcam monitoring is stopped; background alerts are not guaranteed. Raw webcam frames are processed in memory and discarded. Alcohol status is simulation-only; no breath sensor is connected. Emergency Response remains a fictional offline workflow, not a real dispatch service. Admin backups include the SQLite database and local traffic-upload files. Driver Safety does not save image snapshots, so retention applies to traffic uploads and event metadata; the optional blur affects the local webcam preview only.

## Scope lock

The submission prototype has three modules:

1. **AI Traffic Monitoring** — recorded video upload and synthetic sample clips; optional ONNX vehicle/person detection; motion-region fallback when no model is installed; wrong-way candidates with a semantic model; specialist no_helmet/triple_riding classes where available; configurable density thresholds and human review.
2. **Driver Safety** — manually controlled webcam monitoring; face visibility/calibration; experimental Haar-cascade eye-region visibility and face-position-shift cues; three-level visual/sound alerts. It does not detect confirmed eye closure, yawning or gaze direction.
3. **Emergency Response** — manual SOS; simulated impact values; server-enforced 10-second cancellation window; fictional offline map; simulated ambulance route; Police dispatch/cancel/resolve controls. No real GPS, ambulance, hospital or emergency service is connected.

Alcohol detection is **simulation-only** for this submission. GPS coordinates and ambulance movement are simulated. No real emergency service, public traffic signal, eChallan, or government system is connected.

## Phase plan

| Phase | Target window | Work | Exit criteria |
|---|---|---|---|
| 1. Repository audit and foundation | 12 Dec | Inspect current repository, preserve documentation, confirm stack and branch strategy, publish this plan. | Clean feature branch and agreed application structure. |
| 2. UI shell and landing page | 13 Dec | Dark Navy / Red / Amber theme; shield-road-AI visual identity; landing, login, registration, responsive navigation; English default and Hindi toggle. | All screens navigate; no dead buttons; Chrome layout checked. |
| 3. Authentication and data foundation | 14 Dec | First-run Owner Admin setup; password hashing; Police/Driver demo accounts; Driver registration; Police approval; role checks; SQLite schema and event history. | Login, logout, role restrictions and persistent data pass tests. |
| 4. Traffic Monitoring MVP | 15–16 Dec | Video upload/sample selector; video playback; lightweight CPU vehicle detection path; counting and density; lane-direction setup; candidate/review workflow; honest demo fallback. | At least one repeatable traffic-video demonstration; mock/demo events clearly labelled. |
| 5. Driver Safety MVP | 16–17 Dec | User-controlled webcam; face-position calibration; Haar face/eye visibility cues; timed face-loss and attention-shift cues; visual/sound alerts; event acknowledgement; simulated alcohol status. | Automated API tests pass; webcam verified on target laptop; face-loss pauses fatigue cues; limits displayed. |
| 6. Emergency Response MVP | 17 Dec | Manual SOS; simulated impact trigger with server-enforced 10-second cancel window; fictional map; simulated ambulance-route animation; Police dispatch/cancel/resolve actions and event log. | API workflow passes; dashboard scenario and route animation verified on laptop. |
| 7. Integration and admin tools | 18 Dec | Command Centre summaries; CSV export and browser print-to-PDF report; password-confirmed demo-data reset; ZIP database/media backup and restore; daily backup rotation; configurable traffic-upload/event retention; optional webcam preview blur. | Automated workflows pass; report, backup/restore and retention manually verified on the target laptop. |
| 8. QA and submission | 13–20 Dec | **In progress:** Windows launcher (`run_road_rakshak.bat`); clean-install README instructions; final QA checklist; demo runbook; English pitch deck and project report prepared; final README links. Pending: fresh Windows run, browser/module regression, 4 GB RAM measurements, webcam check, backup/restore and print-to-PDF checks, genuine screenshots and final review. | Submission package runs from a fresh setup on the target laptop; manual findings are recorded; genuine screenshots and limitations are included. |

## Priority rules

**Must work for the submission:** app launch, role-based demo login, SQLite event records, clear Demo Mode labels, traffic-video playback and repeatable demo events, webcam start/stop, simulated alcohol/crash flows, Police emergency controls, and a polished Command Centre.

**Attempt as real local AI where feasible:** lightweight vehicle/person detection and webcam face/eye visibility cues. Treat results as experimental candidates, not enforcement decisions.

**Fallback:** predefined demo scenarios may be used when a model is unavailable or too slow. Demo events must be visibly labelled as simulated; they must never be presented as model detections.

**Deferred until selection:** ESP32, MPU6050, MQ-3, physical buzzer/LED/SOS button, physical GPS and hardware communications.

## Technical structure

- `backend/`: FastAPI application, SQLite access, authentication, APIs and tests.
- `dashboard/`: Vanilla HTML, CSS and JavaScript served locally by FastAPI.
- `contracts/`: shared event schemas and sample payloads.
- `docs/`: architecture, safety, hardware roadmap and submission plan.
- `firmware/`: future hardware reference only; not part of the software-only demo.

No React, Tailwind, Bootstrap, Docker requirement, cloud API or internet dependency at runtime.

## Development rules

1. Work on `feature/software-hackathon-mvp`; keep `main` unchanged until the work is reviewed.
2. Complete and test one phase before calling it done.
3. Keep dependencies lean for 4 GB RAM and Windows 10.
4. Store passwords as secure hashes; never commit credentials or secrets.
5. Protect role boundaries on the server, not only in the browser.
6. Keep camera processing local; camera is off until the user starts it.
7. Keep real detections, uncertain candidates and simulated events distinct.
8. Make no claim that this prototype is a certified breathalyser, medical device, traffic-enforcement system or real emergency-dispatch service.
