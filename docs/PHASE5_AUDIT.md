# Phase 5 Audit: Driver Safety Monitoring

Audit date: 13 December 2026. Branch: `feature/software-hackathon-mvp`.

**Overall result: PARTIAL.** The software flow works with a fake camera that shows one still test photo. Real webcam behaviour and detection accuracy have not been tested.

This module is an experimental Haar-cascade demo. It does not detect drowsiness, eye closure, yawning, gaze, medical conditions or alcohol.

## Requirements

| Requirement | Status | Where | Notes |
|---|---|---|---|
| Explicit webcam permission and startup | PASS | `startDriverMonitoring` | Camera starts only on click. Audio is off. |
| Frame processing | PASS | `process_camera_frame` | About 19 ms per 320x240 frame on the cloud test machine. |
| Face visibility | PARTIAL | `_detect_face_and_eyes` | Logic tested. Accuracy on real faces not measured. |
| Eye-region visibility | PARTIAL | same | Glasses, light and head angle can cause false cues. |
| Face-position shift cue | PARTIAL | `process_camera_frame` | Timing tested with a fake detector. |
| Calibration and alerts | PASS (logic) | `calibrate_session`, `maybe_event` | Fixed during this audit. |
| Acknowledgement and history | PASS | `list_events`, `acknowledge_event` | Each user sees only their own events. |
| Privacy and frame disposal | PASS | `_decode_frame` | No frame is written to storage. Preview blur is visual only. |
| CPU/RAM | PARTIAL | | Server process 74 MB after import, 81 MB after 500 random-noise frames. Not measured on the 4 GB laptop. |
| Alcohol status | PASS | `create_alcohol_demo` | Labelled simulated. No sensor is connected. |

## Findings and fixes

| Severity | Finding | Fix |
|---|---|---|
| High | Each Calibrate click added another frame loop (4 clicks: 1.5 to 6 frames per second). | Old timer is cleared first. |
| High | The "high" eye-visibility event was never recorded: the earlier "medium" event's 20 s cooldown blocked it. | Cooldown is per event type and severity. |
| High | A disconnected camera left the screen showing "Monitoring is active". | Monitoring stops and says the camera was lost. |
| Medium | Signing out while the permission prompt was open could leave the camera on. | The new stream is closed at once. |
| Medium | A pause in frames counted as continuous absence. | Timers reset after a gap of more than 3 s. |
| Medium | Sessions stayed "active" after reload, sign-out or server restart. | Stopped on page exit, before sign-out, on the next start and at server startup. |
| Medium | Old readings stayed on screen after Stop. | Indicators are reset. |
| Medium | A small image with huge dimensions could use a lot of memory when decoded. | Header is checked first; only JPEG or PNG up to 1920x1080 pixels. |
| Medium | The page fallback text mentioned eye closure and yawning indicators. | Replaced with the accurate wording. |
| Low | Acknowledged events were labelled "Approved". | Now "Acknowledged". |
| Low | Camera errors showed raw browser text. | Clear English and Hindi messages. |
| Low | The first event was dropped if the computer had been on for under 20 s. | Fixed with the cooldown change. |

## Still open (low)

- With several faces, the largest is used. It may not be the driver.
- Calibration accepts a face whose eyes are not detected.
- A background or minimised tab slows frames; do not rely on alerts there.
- Server messages and event labels stay in English when the Hindi interface is selected.
- Face detection runs on the server's main loop, so a very slow computer may delay other requests.

## Tests run

- `pytest`: 52 passed, including 10 new cases in `tests/test_driver_safety.py`.
- `node --check dashboard/assets/js/app.js`: passed.
- Chromium with a fake camera: repeated calibrate, stop, lost camera, reload, sign-out, permission denied, session closed by server, sign-out during a delayed camera start.
- Full browser run of all modules: 31 of 31 steps passed.

## Manual checks on the laptop (not testable here)

1. Start the camera and allow permission. The camera light turns on.
2. Sit centred and click Calibrate. Face and eyes should show "Visible".
3. Leave the frame for 3 s. Expect a "face not visible" event and a short tone.
4. Close your eyes for 6 s. Expect a medium and then a high event. It may not trigger with glasses or poor light.
5. Move well to one side for 3 s. Expect an attention cue.
6. Click Stop. The camera light turns off.
7. Unplug a USB webcam while monitoring, if you have one.
8. Watch Task Manager for CPU and RAM during 10 minutes of monitoring.

Do this only while stationary, never while driving.
