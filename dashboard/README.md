# Road Rakshak Dashboard

The hackathon submission uses a lightweight **Vanilla HTML, CSS and JavaScript** dashboard served locally by the FastAPI backend.

## Design system

- Dark Navy base, Red critical alerts, Amber warnings, Green normal status.
- English is the default language; Hindi toggle is available.
- Responsive Command Centre layout with separate module views.
- Shield + AI + Road brand direction.
- Google Chrome on Windows 10 is the primary target.

## Planned screens

- Landing page: project overview, modules, demo entry points.
- Authentication: first-run Owner Admin setup, login and registration.
- Command Centre: summary metrics, active alerts, recent events and module status.
- AI Traffic Monitoring: upload/sample video, processing status, vehicle count, density, candidate violations and review queue.
- Driver Safety: explicit camera start/stop, calibration, face visibility and prototype risk indicators.
- Emergency Response: SOS, simulated crash countdown, fictional offline map and ambulance route.
- Event History: filters, evidence snapshots, review state and export actions.
- Admin Settings: users, thresholds, backup/restore, retention, privacy blur and demo reset.

## Runtime rules

- The dashboard must work from localhost without external fonts, CDNs, map tiles or remote APIs.
- The browser camera is requested only after the user starts Driver Monitoring.
- All role permissions must also be enforced by the backend.
- Simulated values and events must be labelled clearly.
- Do not claim that a mock map, sensor value, breath reading or ambulance route is live.

## Folder direction

- `dashboard/index.html`
- `dashboard/assets/css/`
- `dashboard/assets/js/`
- `dashboard/assets/images/`

The pages will be served by FastAPI; no React, TypeScript, Tailwind, Bootstrap or Node build step is required.
