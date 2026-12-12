# MVP Roadmap

## MVP outcome

A software-first integrated demonstration with:
1. CCTV clip → violation candidate → evidence review queue.
2. Phone image/IMU/GPS → pothole candidate → map cluster → repair ticket.
3. ESP32 IMU/GNSS → crash candidate → local cancel countdown → test SOS receiver.
4. Sample crash/traffic/weather records → candidate risk heatmap.
5. Ambulance route → simulated signal-priority request → SUMO/mock controller.

DMS can be added as a local warning demo. Do not include live eChallan submission, actual ERSS dispatch, production alcohol interlock or public signal control in the hackathon MVP.

## 50-day plan

### Days 1–4: scope and safety
Choose one campus/controlled road. Confirm footage ownership and permission. Define event schema, IDs, role permissions, retention, mock integrations and safety register. Exit: signed scope and no public controller/vehicle actuator.

### Days 5–12: data and model baseline
Use IDD and consented local footage. Label motorcycles, riders, helmets, pedestrians, animals, trucks, cars and potholes. Fine-tune or benchmark a compact detector; add tracking and site-specific direction polygons. Split evaluation by camera/date. Exit: reproducible inference and class-wise metrics.

### Days 13–20: API and dashboard
Implement event API, MQTT broker, event storage, evidence references and map/review UI. Add roles and audit history. Add offline retry and idempotency. Exit: replayed events appear on dashboard without duplication.

### Days 21–27: pothole reporting
Capture photo, GPS, heading, speed if available and IMU window. Cluster repeat observations and add repair workflow: reported → triaged → inspection → assigned → repaired → verified. Exit: repeated reports merge and ticket export works.

### Days 28–34: crash/SOS node
Connect ESP32, IMU, GNSS, buzzer, SOS and cancel buttons. Store sensor samples locally. Use transparent multi-sensor rules, countdown and test receiver. Test only on bench/controlled rig; never stage a crash. Exit: network outage does not lose events and explicit SOS is prioritised.

### Days 35–44: DMS, risk and signal simulation
Add eye/yawn/head-pose temporal rules and local warning. Build exposure-normalised risk baseline and compare interpretable regression with LightGBM/XGBoost. Simulate ambulance signal priority with conflict clearance and timeout fallback. Exit: risk model has time/geography validation and mock controller rejects unsafe requests.

### Days 45–50: integrated demo
Use written permission and consented participants. Demonstrate outage/reconnection, full event journey, human review and audit. Publish test results, limitations, actual costs and backlog. Exit: reproducible demo and production-readiness gap list.

## Team split

| Role | Ownership |
|---|---|
| CV / AI | Model, tracking, dataset and metrics |
| Embedded / IoT | ESP32 firmware, sensors, offline queue |
| Backend | API, MQTT, database, storage and adapters |
| Frontend / GIS | Map dashboard, filters and review flow |
| Product / field | Permissions, workflows, KPIs, privacy and demo |

## Acceptance metrics

Report measured values, not unsupported target claims:
- Per-class precision/recall/F1 by camera, light and weather.
- Speed absolute error against calibrated reference.
- Pothole precision after inspection, duplicate rate and location error.
- DMS false alerts/hour and sensitivity across occlusion/lighting.
- Crash recall and false triggers/hour across potholes, braking and benign movement.
- p50/p95 event-to-dashboard latency and offline event delivery rate.
- Green corridor simulation travel-time change and safe-release success.

## API starter

See `backend/app/main.py` and `contracts/event.schema.json`. Production requires device authentication, user OIDC/OAuth2, audit trail, storage encryption, role checks, monitoring and approved integrations. Browser-side button hiding is not access control.
