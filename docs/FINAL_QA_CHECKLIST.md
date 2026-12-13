# Final QA Checklist — Road Rakshak

**Submission deadline:** 20 December 2026  
**QA baseline:** 13 December 2026  
**Target:** Windows 10, 4 GB RAM, Google Chrome, Python 3.11+

This checklist separates automated checks from tests that require the actual Windows laptop and webcam. Do not mark manual items complete until they have been run on the target machine.

## 1. Current verification status

| Area | Evidence | Status |
|---|---|---|
| Backend regression | Latest successful GitHub Actions run: 22 passed, 1 warning. The following commit changed docs only; backend code was unchanged. After the Phase 1 repairs, 26 tests passed locally on Linux (Python 3.11 and 3.13); They also passed on GitHub Actions on Windows and Ubuntu, Python 3.11 and 3.12 ([CI run 49066769233](https://github.com/anmol20prince30-lgtm/road-rashak/actions/runs/49066769233)). | Automated pass |
| Dashboard JavaScript/reference checks | Syntax, DOM references and translation keys checked during development. | Partial automated pass |
| End-to-end browser run (13 December) | 28 automated flows passed in headless Chromium on Linux: all roles, traffic samples, driver camera with a test-image feed, emergency, admin backup/restore/reset, 390 px layout. Fixed: unreadable validation errors, lost clicks in the emergency list, hidden save message, stuck video jobs, sideways scroll, outdated phase wording. | Automated pass; repeat by hand on the laptop |
| Windows clean install | Not yet verified on the submission laptop. | Manual pending |
| Chrome responsive layout | Not yet verified on the submission laptop. | Manual pending |
| Laptop CPU/RAM behaviour | Not yet benchmarked on the submission laptop. | Manual pending |
| Webcam behaviour | Not yet verified on the submission laptop. | Manual pending |
| Traffic and Emergency workflows | Automated backend coverage exists; end-to-end browser verification remains. | Manual pending |
| Print, backup/restore and retention | Automated API coverage exists; Windows file handling and browser printing remain. | Manual pending |

Latest successful CI run: [Road Rakshak CI — run 22](https://github.com/anmol20prince30-lgtm/road-rashak/actions/runs/49060181892)

## 2. Fresh setup on Windows

- [ ] Use Windows 10 and install Python 3.11 or newer.
- [ ] Clone/extract the repository to a writable folder.
- [ ] Double-click run_road_rakshak.bat from the repository root.
- [ ] On first launch, allow package installation to finish. Internet is needed for initial dependency installation.
- [ ] Open http://127.0.0.1:8000/ in Chrome.
- [ ] Confirm the dashboard loads without a blank page or visible console error.
- [ ] Open http://127.0.0.1:8000/healthz and confirm the healthy JSON response.
- [ ] Stop with Ctrl+C and restart once to confirm SQLite data persists.
- [ ] Confirm the local demo does not require a cloud API, external map tiles, CDN or remote login.

Manual dependency refresh:

    cd backend
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

Backend regression:

    cd backend
    .venv\Scripts\Activate.ps1
    python -m pytest -q

## 3. Authentication and role checks

- [ ] First-run Owner Admin setup works.
- [ ] Save the generated demo account passwords when first shown; they are displayed only once.
- [ ] Owner Admin can sign in and sign out.
- [ ] Driver registration and sign-in work.
- [ ] Police registration remains pending until Owner Admin approval.
- [ ] Owner Admin can approve a Police account.
- [ ] Driver cannot use Police/Admin actions through direct API calls.
- [ ] Police cannot access Owner Admin settings or backup/restore controls.
- [ ] Refreshing preserves a valid session; signing out removes access.

Use fictional demo identities only. Never use personal passwords or real citizen data.

## 4. Traffic Monitoring

- [ ] Open Traffic Monitoring and inspect model/status information.
- [ ] Play both bundled synthetic sample videos.
- [ ] Upload a small test clip (below the 40 MB limit).
- [ ] Confirm upload status and processing-job state are understandable.
- [ ] Confirm processing completes without freezing the browser.
- [ ] Open the candidate/review queue and approve or reject a candidate.
- [ ] Trigger a predefined demo scenario and verify it is visibly labelled simulated.
- [ ] Confirm the no-model fallback is explained as motion-region estimation, not vehicle/person/helmet recognition.

**Important:** no ONNX model is bundled by default. The OpenCV motion fallback does not semantically identify vehicles, riders, people or violations. Helmet/triple-riding candidates require a specialist model with the relevant classes. Do not present a motion region as a real traffic-law violation.

## 5. Driver Safety

- [ ] Webcam is off by default.
- [ ] Explicit start control requests camera permission.
- [ ] Check face visibility/calibration guidance under normal room lighting.
- [ ] Move out of frame and return; inspect the awareness cue.
- [ ] Acknowledge a warning and inspect the event timeline.
- [ ] Stop the webcam and confirm the camera indicator turns off.
- [ ] Verify preview blur if enabled.
- [ ] Confirm the UI does not claim certified drowsiness, eye-closure, gaze, medical or alcohol detection.

Current cues are experimental face visibility, eye-region visibility and face-position shift. They are not validated fatigue detection. Alcohol status is simulation-only; no breath sensor is connected. Webcam frames are processed locally in memory and discarded, not saved.

## 6. Emergency Response

- [ ] Raise a manual SOS and verify it appears in the incident queue.
- [ ] Trigger a simulated impact alert.
- [ ] Cancel inside the server-enforced 10-second cancellation window.
- [ ] Trigger another simulated impact alert and allow the window to expire.
- [ ] Refresh the queue and confirm auto-confirmation after expiry.
- [ ] Sign in as Police and test dispatch, cancellation and resolution.
- [ ] Inspect action history.
- [ ] Check the fictional route/ambulance animation remains responsive.

Incidents, coordinates, hospital locations, routes and ambulance movement are simulated. Do not contact real emergency services or describe this as a dispatch integration.

## 7. Admin Command Centre

- [ ] Owner Admin sees combined module summaries and recent activity.
- [ ] Download CSV export and open it in a spreadsheet viewer.
- [ ] Use browser Print → Save as PDF for the printable report.
- [ ] Create a ZIP backup and confirm it includes the SQLite database and uploaded traffic media.
- [ ] Download the backup and store it outside the repository.
- [ ] Test restore with a demo backup only; confirm Owner Admin identity/password validation.
- [ ] Run demo-data reset only after making a backup; confirm accounts and module settings remain.
- [ ] Change retention/backup settings to a safe test value and inspect the saved settings.
- [ ] Verify cleanup with disposable demo records and a backup available.
- [ ] Confirm backups and uploaded media are not committed to Git.

## 8. Low-spec performance checks

Close unrelated heavy applications and unnecessary Chrome tabs. Start with bundled sample clips; do not begin with a large, high-resolution recording.

| Test | Observe | Record |
|---|---|---|
| Idle dashboard for 2 minutes | Responsiveness and memory trend | ______ |
| Sample traffic clip | Completion, CPU and RAM peak | ______ |
| Webcam for 2 minutes | Frame cadence, lag, CPU/RAM and heat | ______ |
| Emergency route animation | Smoothness and browser responsiveness | ______ |
| Admin overview/CSV | Loading time and successful download | ______ |

Do not claim frame rate, accuracy, latency or memory figures unless measured on the actual device. If performance is poor, demo one module at a time, use a small sample clip and avoid optional ONNX weights.

## 9. Privacy and presentation safety

- [ ] Use synthetic video and fictional user records.
- [ ] Do not record/publish identifiable faces, number plates or private CCTV without permission.
- [ ] Keep the server bound to 127.0.0.1; do not expose it to a public network.
- [ ] Do not publish credentials, database files, backup ZIPs or webcam footage.
- [ ] Explain that AI outputs are experimental candidates requiring human review.
- [ ] Explain that this prototype is not certified for law enforcement, medical use, breath testing or emergency dispatch.

## 10. Final submission gate

- [ ] Fresh setup and launcher verified on target Windows laptop.
- [ ] Critical manual checks completed, or known issues explicitly listed.
- [ ] Latest GitHub Actions backend workflow passes.
- [ ] Capture genuine screenshots from the running app: Landing, Traffic, Driver Safety, Emergency Response and Admin Command Centre.
- [ ] Replace presentation/report screenshot placeholders with genuine captures; never use mock screenshots as proof of testing.
- [ ] Review English pitch deck and report for consistent scope and limitations.
- [ ] Ensure the submission branch and README point to the reviewed commit.
- [ ] Keep main unchanged until the project owner chooses to merge.

## Laptop test record

| Field | Value |
|---|---|
| Test date/time | ______________________________ |
| Windows version | ______________________________ |
| Python version | ______________________________ |
| RAM | ______________________________ |
| Chrome version | ______________________________ |
| Webcam make/model (optional) | ______________________________ |
| Passed checks | ______________________________ |
| Failed/slow checks | ______________________________ |
| Screenshots folder | ______________________________ |
