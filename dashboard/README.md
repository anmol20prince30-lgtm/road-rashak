# Road Rakshak Dashboard

Phase 2 delivers a self-contained **Vanilla HTML, CSS and JavaScript** landing page and interface shell.

## Preview locally

1. Download or clone the repository.
2. Open `dashboard/index.html` directly in Google Chrome.
3. Use the top navigation to explore Platform, Modules and How it works.
4. Use the language control to switch between English and Hindi.
5. Use **Log in** or **Get started** to open the login/register UI preview.

No Node.js, CDN, remote font, remote map tile or internet connection is required to preview this phase.

## What's included in Phase 2

- Dark Navy / Red / Amber visual system with Cyan highlights.
- Shield + AI + Road inline SVG brand mark.
- Responsive landing page and mobile navigation.
- English default language and Hindi toggle.
- Command Centre visual preview with explicitly labelled sample values.
- Three module overview cards: Traffic Monitoring, Driver Safety and Emergency Response.
- Workflow and safety-principles sections.
- Login and registration dialog UI with role selectors.

## Important current limitations

- Login and registration forms are **UI previews only**. They do not authenticate, create accounts or save credentials. Secure authentication and first-run Owner Admin setup are Phase 3 work.
- The Command Centre numbers and event rows are illustrative sample data, not live detections.
- AI, webcam processing, event storage, reports and emergency workflows are not connected in this phase.
- The language toggle translates the landing page and auth shell; later dashboard views will be added to the same translation system.

## Design and runtime rules

- Pure CSS, no Bootstrap, Tailwind, React or external font.
- Local assets only.
- Camera must not start from the landing page. Driver monitoring will request permission only after an explicit user action in a later phase.
- Simulated values, demo events and AI candidates must remain clearly distinguished.
- Google Chrome on Windows 10 is the primary presentation target.

## Files

- `dashboard/index.html`
- `dashboard/assets/css/styles.css`
- `dashboard/assets/js/app.js`
