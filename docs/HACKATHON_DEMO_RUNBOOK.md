# Hackathon Demo Runbook — Road Rakshak

**Recommended demo length:** 5–7 minutes  
**Run mode:** Local Windows laptop, Chrome, FastAPI + SQLite  
**Audience:** Hackathon jury / technical reviewers

## Before the jury arrives

1. Start the project from the repository root with run_road_rakshak.bat.
2. Open http://127.0.0.1:8000/ and confirm the local dashboard is ready.
3. Use a prepared demo database with fictional records. Keep a backup outside the repository.
4. Keep two small synthetic traffic clips available. Do not depend on a live internet connection or cloud AI.
5. Check the webcam permission and lighting. Keep it off until the Driver Safety section.
6. Close unnecessary applications and browser tabs on the 4 GB RAM laptop.
7. Keep this limitation statement ready: Road Rakshak is a software-first hackathon prototype, not a certified enforcement, medical, breath-testing or emergency-dispatch product.

## Suggested 6-minute story

### 0:00–0:40 — The problem and the idea

Say:

"Road safety incidents are not isolated. Traffic violations, driver awareness and emergency response are often handled in separate systems. Road Rakshak demonstrates one local command centre that connects these workflows and keeps a human reviewer in control."

Show the landing page and the three modules. State that the demo is offline-first and software-only; physical sensors are future work.

### 0:40–2:00 — AI Traffic Monitoring

1. Open Traffic Monitoring.
2. Explain the sample-video upload and local processing flow.
3. Play a bundled synthetic clip and show the processed job/candidate workflow.
4. Open the review queue and approve or reject a candidate.
5. Show one clearly labelled simulated scenario if needed.

Say:

"Without optional ONNX weights, the current fallback estimates moving image regions. It does not recognise a helmet, rider count or vehicle class. Specialist classes are needed for helmet and triple-riding candidates. Any candidate is for human review, not automatic enforcement."

Do not describe a motion blob or synthetic scenario as an AI violation detection.

### 2:00–3:10 — Driver Safety

1. Open Driver Safety.
2. Explain that the webcam starts only after the user explicitly clicks Start and grants permission.
3. Start the camera and show calibration/face visibility guidance.
4. Demonstrate a simple face-in-frame / face-position cue and acknowledge an event.
5. Stop the webcam and point out that frames are processed locally in memory and discarded.

Say:

"This is an experimental awareness prototype. It uses face visibility, eye-region visibility and face-position shift cues. It is not a validated drowsiness, eye-closure or gaze detector. Alcohol status is simulated because this software-only build has no breath sensor."

If camera permission or CPU performance fails, do not fake a live result. Explain the workflow and show its UI with the camera stopped.

### 3:10–4:30 — Emergency Response

1. Open Emergency Response.
2. Raise a manual SOS.
3. Show a simulated impact alert and its 10-second cancellation window; cancel it.
4. Raise another demo alert and let the window expire, then refresh the queue.
5. Switch to Police controls and demonstrate dispatch/resolve on the simulated incident.
6. Show the fictional route animation.

Say:

"The route, coordinates, hospital and ambulance are fictional demo data. The prototype does not contact an ambulance, hospital, police control room or public emergency service."

### 4:30–5:40 — Command Centre and admin

1. Open the Owner Admin Command Centre.
2. Show the combined counts and recent activity.
3. Download the CSV export.
4. Open the printable report and mention browser Print → Save as PDF.
5. Point out backup/restore, reset and retention controls; do not restore or reset the live demo database in front of the jury unless that exact action has been rehearsed with a disposable copy.

Say:

"The Admin tools help an operator review activity, export reports and preserve local demo records. Backup archives include the SQLite database and traffic uploads; optional model weights are not included."

### 5:40–6:10 — Close with the roadmap

Say:

"The current submission focuses on a working local software prototype. The next engineering stage is careful laptop and field validation, then optional hardware integration such as a physical SOS input, GPS and sensor modules. We will only claim measured detection performance after collecting a suitable dataset and evaluating it."

## Likely jury questions

**Is helmet detection live?**  
Not in the default build. The default motion fallback does not classify helmets. A specialist ONNX model with the correct class must be supplied and validated.

**Does it detect drowsiness?**  
It demonstrates experimental face/eye-region visibility and face-position cues. It is not a validated fatigue detector and must not be used for medical or enforcement decisions.

**Does it detect alcohol?**  
No. Alcohol status is a simulated UI workflow. There is no physical breath sensor in this submission.

**Can it call an ambulance?**  
No. The emergency queue, coordinates and route are simulated; no real service is connected.

**Does it store webcam video?**  
No. Frames are processed locally in memory and discarded. The preview blur option changes only the displayed preview.

**Why no hardware?**  
The hackathon submission is intentionally software-first to validate workflows before spending on hardware. Sensor and embedded integration is a later phase.

**What is the next validation step?**  
Run the full QA checklist on the target Windows laptop, record CPU/RAM behaviour and false-positive examples, then evaluate any optional model against a labelled dataset.

## Demo recovery plan

- **Server does not start:** stop duplicate Python servers, read the terminal error, verify Python 3.11+ and re-run the launcher.
- **First-time setup has no internet:** use a machine where dependencies can be installed first; do not promise a fully fresh offline install.
- **Traffic processing is slow:** use the smallest synthetic sample clip and avoid optional ONNX models.
- **Webcam is unavailable:** do not simulate a real camera feed; explain the tested UI and show the camera stopped.
- **Browser map animation stutters:** describe it as a fictional illustrative route and continue to Police queue/actions.
- **A feature fails live:** disclose the issue clearly, avoid inventing a successful result and move to the next rehearsed module.

## Final rule

Only show what has been verified on the demo laptop. Keep all simulated data labelled, never make enforcement decisions from prototype candidates, and never imply connection to real emergency services.
