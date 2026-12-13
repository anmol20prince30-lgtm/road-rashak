# Road Rakshak — Remaining Gaps and Completion Tracker

**Working branch:** `feature/software-hackathon-mvp`  
**Submission target:** 20 December 2026  
**Rule:** software-only fixes must not be described as real hardware, medical, AI accuracy or emergency-service integrations.

| # | Gap | Verified status | Planned action / boundary |
|---:|---|---|---|
| 1 | Genuine helmet and triple-riding detection | OPEN / MODEL-DEPENDENT | Verify model classes and inference path. Requires specialist trained data/model; never label synthetic events as detections. |
| 2 | No-ONNX fallback is motion-region counting | DOCUMENTED LIMITATION | Keep UI/docs explicit that motion and density are not semantic vehicle/violation detection. |
| 3 | Built-in clips are synthetic | DOCUMENTED LIMITATION | Mark samples as synthetic; real road footage must be lawfully sourced and tested separately. |
| 4 | YOLOv5n real-road accuracy is unmeasured | OPEN / DATA-DEPENDENT | Build a labelled, camera-separated evaluation set and report precision/recall/F1; do not invent accuracy. |
| 5 | Driver Safety is an experimental Haar cue | DOCUMENTED LIMITATION | Keep claims limited to face/eye-region visibility and face-position shift. |
| 6 | Largest face may not be the driver | FIX IMPLEMENTED — CI PASS | Multi-face frames are treated as ambiguous; the detector no longer selects the largest face. Physical webcam verification remains pending. |
| 7 | GPS, dispatch, signals and MQ-3 are simulated/offline | HARDWARE / API DEPENDENCY | Keep simulation labels; integrate only with real hardware/services after testing. |
| 8 | Approved Police account cannot be disabled | IMPLEMENTED — CI PASS | Owner Admin can disable/enable active Police accounts; disabling revokes active sessions. |
| 9 | User/Admin password change is missing | IMPLEMENTED — CI PASS | Masked password form, current-password verification, session revocation and current-session renewal. |
| 10 | Login lockout is short and memory-only | IMPLEMENTED — CI PASS | SQLite-backed five-attempt lockout escalates from 60 seconds up to 15 minutes and survives process-state reset. No per-IP/MFA/CAPTCHA protection is included. |
| 11 | Old backup requires the old password hash | IMPLEMENTED — CI PASS | Restore verifies the live password and preserves its current PBKDF2 hash after backup identity validation. |
| 12 | Hindi mode leaves backend messages/event labels in English | IMPLEMENTED FOR KNOWN MESSAGES | All 78 explicit backend HTTPException detail strings are mapped; known module events, Admin activity, Traffic candidates and Emergency history are translated. Dynamic validation/unknown future messages retain English fallback. |
| 13 | Phase 6/7 audit was interrupted | AUDIT COMPLETED | See `PHASE6_AUDIT.md` and `PHASE7_AUDIT.md`; implementation gaps remain listed here. |
| 14 | Main and feature branches differ | VERIFIED / BRANCH MANAGEMENT | At this check, feature is 20 commits ahead and 2 behind main; main HEAD is 452d8b2. The two main-only commits must be reviewed before any merge. Keep development on feature; do not force-update main. |
| 15 | Background-tab timers/alerts are unreliable | PARTIALLY MITIGATED | Server deadline remains authoritative; hidden tabs suspend webcam monitoring and emergency queue refreshes when visible. Browser push/background alarms are not provided. |
| 16 | Calibration can pass without visible eyes | FIX IMPLEMENTED — CI PASS | Calibration rejects absent eye-region detection and clears stale baselines before retry. Physical webcam QA remains pending. |
| 17 | Target 4 GB RAM performance is unbenchmarked | OPEN / MANUAL QA | Benchmark with Task Manager and record CPU/RAM/video size/duration on target laptop. |
| 18 | YOLO licensing/attribution must be checked | OPEN / MODEL-DEPENDENT | Verify actual code, model weights, runtime and dataset licences before bundling/distribution. |
| 19 | Emergency route/distance/ETA are static demo values | DOCUMENTED LIMITATION | Keep fictional/offline labels; no live routing claims. |
| 20 | Old Driver Safety events remain unacknowledged | IMPROVED — CI PASS | Pending events are listed first and the timeline paginates older records, so older pending items remain reachable. Each event still requires individual acknowledgement. |

## Remaining completion order

1. Obtain lawfully sourced, representative road footage and annotate it for evaluation; do not use synthetic clips as a road-accuracy benchmark.
2. Train or obtain a specialist model for helmet and triple-riding classes, then evaluate it per class with precision, recall, F1 and false-positive review.
3. Verify the exact model weights, code, runtime and dataset licences/attribution before redistribution.
4. Run the target Windows/Chrome laptop QA checklist, including webcam lighting/glasses/multi-face tests, background-tab recovery, backup/restore and browser print-to-PDF.
5. Fill the 4 GB RAM performance results sheet using Task Manager on the actual laptop.
6. Treat GPS, MQ-3, traffic signals, live ambulance/hospital routing and dispatch as future hardware/API integrations; they remain simulations in this prototype.

## Manual checks not possible through repository inspection

- Webcam permission and face/eye visibility with real lighting/glasses.
- Multiple people in webcam frame and correct driver selection.
- Actual real-road footage/model accuracy.
- 4 GB RAM long-run speed and memory use.
- Physical GPS, MQ-3, ESP32, signals, ambulance or hospital APIs.
- Windows/Chrome camera, print, backup/restore and background-tab behaviour.
