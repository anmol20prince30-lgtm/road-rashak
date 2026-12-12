# Road Rakshak Dashboard

The dashboard is a self-contained Vanilla HTML, CSS and JavaScript application served from the same local origin as FastAPI.

## Run the application

Do not open dashboard/index.html directly for authenticated use. Start the FastAPI server so the UI can call the local authentication API.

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

1. On first launch, create the single Owner Admin account with a strong password of at least 12 characters.
2. Setup creates two demo accounts: demo.police and demo.driver.
3. Randomly generated demo passwords are shown once. Save them before leaving the setup screen.
4. The Owner Admin is signed in automatically.
5. Use quick demo-login buttons during the current browser session, or enter saved credentials manually later.

Passwords are hashed with PBKDF2-HMAC-SHA256 before storage. Login sessions use an HttpOnly, SameSite=Strict cookie and expire after 12 hours. Demo credentials are random, are not hardcoded in the repository and are not stored in plaintext in SQLite.

## Registration and roles

- Owner Admin: created once by first-run setup; only one Owner Admin is allowed.
- Driver: self-registration activates the account immediately.
- Traffic Police: self-registration creates a pending account; Owner Admin must approve or reject it.
- Owner Admin can list users and process pending Police registrations.
- Login checks that the selected role matches the account.
- Logout deletes the server-side session and clears the session cookie.

## What's included

- Dark Navy / Red / Amber visual system with Cyan highlights.
- Shield + AI + Road inline SVG brand mark.
- Responsive landing page, module overview cards and mobile navigation.
- English default language and Hindi toggle.
- Illustrative Command Centre preview with explicitly labelled sample values.
- First-run Owner Admin setup and live login/registration forms.
- Owner Admin workspace with pending Police approval controls.
- Driver and Traffic Police authenticated workspace shells.

## Current limitations

- Traffic, Driver Safety and Emergency Response screens are overview/placeholder shells until their respective phases.
- Command Centre numbers and landing preview events are illustrative sample data, not live detections.
- Demo passwords are shown once during first-run setup. Keep a secure copy; they are not recoverable from the database.
- The local prototype is intended for a trusted demo machine, not internet-facing production deployment.

## Design and runtime rules

- Pure CSS; no Bootstrap, Tailwind, React or external fonts.
- Local assets only; no CDN, remote map tile or remote API.
- Camera must not start from the landing page. Driver monitoring will request permission only after an explicit user action.
- Simulated values, demo events and AI candidates must remain clearly distinguished.
- Google Chrome on Windows 10 is the primary presentation target.

## Files

- dashboard/index.html
- dashboard/assets/css/styles.css
- dashboard/assets/js/app.js
