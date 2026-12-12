# Road Rakshak — System Architecture

## 1. Product objectives

Road Rakshak addresses five connected needs: observe dangerous conditions, warn locally, create reviewable evidence, identify risk patterns, and coordinate responders. It is designed for Indian roads: mixed traffic, inconsistent markings, unprotected road users, varied camera quality, hot/dusty/rainy conditions, multiple road-owning agencies and patchy mobile connectivity.

## 2. Logical layers

### Field and edge layer

| Node | Inputs | Local responsibility | Output |
|---|---|---|---|
| CCTV edge node | Authorised RTSP/ONVIF stream | Detection, tracking, lane-direction rules, evidence clipping | Violation candidate |
| Phone / dashcam | Camera, GNSS, accelerometer, gyroscope | Pothole/debris candidate with motion and location context | Hazard event |
| Driver monitoring | Driver-facing IR camera | Eye closure, yawning, head pose and gaze-away sequence | Local audio/visual alert |
| Vehicle SOS | IMU, GNSS, SOS/cancel button | Crash-candidate fusion, countdown and offline queue | High-priority SOS |
| Retrofit ADAS | Forward camera, optional automotive radar | Object tracking and conservative risk estimation | Local driver warning |
| Junction interface | Approved controller protocol | Controller-side validation and safe phase transitions | Accepted/rejected priority state |

### Connectivity

- MQTT over TLS for telemetry, device health and compact events.
- HTTPS REST for user actions, event ingestion and workflows.
- Store-and-forward local queue; UUID and sequence number make retries idempotent.
- 4G/LTE where available; approved SMS fallback may carry a compact emergency payload.
- Preserve UTC timestamp, GNSS accuracy, coordinate age and monotonic sequence.
- Do not assume continuous 4G/5G on every highway.

### Cloud / platform layer

1. Device gateway: authentication, schema validation, rate limits and tenant routing.
2. Event ingestion: MQTT broker and HTTPS API; durable queue absorbs bursts and outages.
3. Application services: event, evidence, review, maintenance, fleet, dispatch and authorised adapters.
4. Database: PostgreSQL + PostGIS for events, roads and route geometry; TimescaleDB only if telemetry volume warrants it.
5. Evidence: encrypted object storage, hashes, short-lived download links and retention controls.
6. Analytics: Python batch jobs, geospatial aggregation and monitored model releases.
7. Dashboards: separate permissions for police, road maintenance, fleet, dispatch and traffic-control staff.

For an MVP, one FastAPI service + SQLite is enough. Move to PostgreSQL/PostGIS and MQTT after the event workflow is stable; avoid premature microservices.

## 3. Traffic and road-hazard monitoring

### Violation candidate pipeline

1. Connect to an authorised camera/NVR.
2. Detect motorcycles, riders, people, cars, trucks and other relevant road users.
3. Track objects across frames with ByteTrack or OC-SORT.
4. Apply multi-frame rules for helmet absence, triple riding and wrong-way movement.
5. For speed, use calibrated road-plane geometry or validated radar. Pixel displacement alone is not a legal speed measurement.
6. Create a case with camera/site ID, time, confidence, model version, annotated frames, short clip and integrity hash.
7. Queue the case for an authorised officer.
8. Only an approved government connector can submit an approved case to eChallan.

### Road-hazard workflow

Phone/dashcam images propose pothole, debris, waterlogging or shoulder-damage candidates. IMU impact windows and GNSS position provide corroboration. The client queues observations offline. PostGIS snaps events to road segments and clusters repeat reports. A road authority inspects and assigns repair; closure needs inspection or accepted before/after evidence.

Vision-based pothole depth is only a proxy, not a civil-engineering survey.

## 4. Driver monitoring and sobriety

DMS runs locally with an IR camera. Use temporal PERCLOS/eye-closure, yawn, head-pose and gaze-away indicators, not one-frame rules. Warn the driver with a buzzer/voice/haptic alert. Upload minimal event metadata by default, not continuous cabin video.

An MQ-3 module may be used only for a bench demo. A real interlock needs a calibrated electrochemical fuel-cell breath instrument, sample-quality checks, calibration records, anti-tamper design and vehicle-specific qualified installation. It may inhibit a *new start* after an accepted failed test; it must never stop a running engine.

## 5. Warning-only retrofit ADAS

Use a forward camera for cars, trucks, buses, two-wheelers, three-wheelers, pedestrians, cyclists, animals and road hazards. Tracking and relative-motion estimation feed a conservative time-to-collision warning. Monocular metric depth is uncertain; use calibrated geometry, stereo/depth or radar when required. Enable lane-departure warnings only when lane confidence is high. Use corner radar for production blind-spot detection. Do not include autonomous steering or braking in the first version.

## 6. Predictive road-risk analytics

Inputs include authorised historical crash data, road geometry, junction type, roadworks, lighting, traffic exposure, weather, maintenance reports and aggregated near-miss/violation proxies. Use road segments or H3 cells and fixed time windows.

Start with exposure-normalised rates and Poisson/negative-binomial regression. Compare LightGBM/XGBoost for ranking candidate risk. Validate by time and geography, avoid future-data leakage, and show uncertainty, sample counts and last-refresh time. Predictions are candidate high-risk zones; only competent authorities designate official blackspots.

## 7. Crash SOS and green corridor

### Crash detection

Fuse high-g IMU peak, angular movement/rollover pattern, speed change, GNSS motion and optional read-only vehicle impact signal. Require multi-sensor agreement or a strong high-severity signature to reduce false alarms from potholes and harsh braking. Start a local audible cancellation countdown; an explicit SOS button bypasses it. Queue events during network loss, retry with priority and retain a manual SOS path.

### Green corridor

Dispatch confirms the ambulance and destination; routing chooses a route; an authorised traffic-control centre sends priority requests to compatible controllers. Each local controller checks direction, conflict matrix and pedestrian clearance before granting a transition. It acknowledges/rejects the request and restores its normal plan after passage. Link/controller faults return to the approved local timing plan. Use SUMO or a mock controller for the MVP.

## 8. Edge versus cloud

| Function | Edge | Cloud |
|---|---|---|
| DMS / ADAS | Immediate warning | Fleet trends and model updates |
| Crash detection | Sensor fusion, countdown, offline SOS | Dispatcher workflow and audit |
| CCTV analytics | Detection, tracking, event clip | Review, retention and approved enforcement adapter |
| Pothole | Candidate capture and queue | Deduplication, road-owner routing and repair SLA |
| Risk prediction | Optional counters | Historical analytics and maps |
| Signal priority | Controller's safety logic | Route coordination and request orchestration |

Cloud loss must not disable local safety functions. Raw video should remain on a local encrypted ring buffer unless an approved event clip is required.

## 9. Common event envelope

All modules use the versioned contract in `contracts/event.schema.json`. Each event has a UUID, type, module, device, UTC time, location quality, confidence, severity, model version, evidence references, offline flag and module-specific payload. Devices must omit unavailable readings rather than inventing coordinates or measurements.

## 10. Security, privacy and reliability

- Per-device certificates or provisioned asymmetric keys; revoke lost devices.
- TLS in transit, encryption at rest and role-based agency access.
- Signed event envelopes, sequence numbers, evidence hashes and append-only audit history.
- OIDC/OAuth2 for people; mTLS/device credentials for hardware in production.
- Data minimisation, purpose limitation, retention schedule and deletion jobs.
- DMS inference local by default; avoid uploading face/cabin video continuously.
- Signed firmware/model updates, staged rollout and rollback.
- Monitor false positives by camera, road type, light and weather.
- Safe fallback for missing internet, GNSS errors, camera occlusion and signal-controller faults.

## 11. Authority boundaries

MoRTH National Transport Repository access, eChallan submission and vehicle data use require the applicable formal government approval and security conditions. ERSS-112 is state/UT-centric; an IoT channel listing does not grant a public API. Live signal priority requires the authorised traffic-control centre and compatible controllers. Student demos must use mock adapters and must not send simulated emergencies to real PSAPs or connect to public signal wiring.
