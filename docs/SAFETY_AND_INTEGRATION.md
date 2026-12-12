# Safety, Privacy and Government Integration

## 1. Legal enforcement

AI output is a candidate event, not an automatic legal finding. The evidence package should include camera/site identity, timestamp, location quality, track, model version, confidence, original/annotated frames, short clip and hash. An authorised officer must review it before any external submission. The MVP uses a mock eChallan adapter.

MoRTH's National Transport Repository policy dated 20 August 2025 describes controlled API/data access, approval and security safeguards. Do not scrape eChallan/Vahan portals or use personal credentials. A production connector requires the relevant government approval, purpose and data agreement.

## 2. Emergency response

MHA ERSS-112 is state/UT-centric and documents multiple channels including IoT-originated signals. This does not imply an open public API. Use a test dispatcher in the MVP. Live deployment must coordinate with the relevant state/UT PSAP and its approved technical/operational process. Never send simulated incidents to the real 112 system.

## 3. Signal pre-emption

Use SUMO or a mock controller for demos. Live signal priority requires written traffic-authority approval, compatible controller interface, authentication, route confirmation, conflict matrix, pedestrian clearance, local controller acknowledgement, timeout and safe fallback. The central cloud must never directly force a conflicting green. Link failure restores the locally approved timing plan.

## 4. Vehicle safety

- No automatic steering or braking in the initial ADAS retrofit.
- No engine shutdown while moving.
- A breath interlock may only inhibit a new start, with documented fault and recovery behaviour.
- MQ-3 is not an evidentiary breathalyser.
- Do not connect student prototypes to airbags or safety-critical CAN controls.
- Vehicle power requires fuse, transient, reverse-polarity, thermal and EMI engineering review.
- Installation and road testing require qualified supervision and applicable approvals.

AIS-140/CMVR requirements are relevant to specified public-service vehicle location tracking and emergency-button systems. A DIY ESP32 device is not an AIS-140-certified product.

## 5. Privacy and security

- Define purpose, lawful basis, notice, access roles and retention before capture.
- Minimise plate/face data and restrict evidence access.
- Keep DMS inference local; do not upload continuous cabin video by default.
- Encrypt transport and stored evidence; use per-device identity and revocation.
- Maintain immutable reviewer/action audit records.
- Automatically expire data according to approved retention rules; log legal holds.
- Review the DPDP Act, DPDP Rules and other applicable requirements with the deployment authority before a pilot.

## 6. Failure-safe behaviour

| Failure | Required behaviour |
|---|---|
| Network outage | Local warning continues; events queue and retry |
| GNSS poor | Keep event with location-quality flag; do not fabricate coordinates |
| Camera obscured | Mark device degraded; suppress low-confidence evidence |
| Model drift | Monitor by site/weather; canary and rollback |
| Duplicate SOS retry | Idempotent event ID; retain distinct incident IDs |
| Signal controller fault | Local controller returns to approved timing |
| Breath sensor stale/faulty | Do not claim valid alcohol reading |
| DMS camera blocked | Warn DMS unavailable; do not label driver sleepy |

## 7. Pilot checklist

- Written site/camera/vehicle permission.
- Data provenance, privacy notice and retention plan.
- Local test set and independent evaluation.
- Electrical and mechanical review.
- False-positive crash tests and manual SOS fallback.
- Named human reviewers and response owners.
- No live challan, ERSS or signal connection without written authority approval.
- Incident handling, rollback, support and device-disable procedures.
