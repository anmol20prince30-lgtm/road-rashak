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
- Driver: self-registration activates immediately. Driver Safety arrives in Phase 5.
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

## Design and runtime rules

- Pure CSS; no Bootstrap, Tailwind, React or external fonts.
- Local assets only; no CDN, remote map tile or remote API.
- Camera does not start from the landing page. Driver monitoring will request permission only after explicit user action.
- Sample metrics, simulated events and actual model candidates must remain visibly distinct.
- Google Chrome on Windows 10 is the primary target.

## Files

- dashboard/index.html
- dashboard/assets/css/styles.css
- dashboard/assets/js/app.js
- dashboard/assets/samples/sample-lane.mp4
- dashboard/assets/samples/sample-intersection.mp4
