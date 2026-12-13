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
| Calibration and alerts | PASS (logic) | calibrate_session, maybe_event | Calibration requires visible eye regions and clears a previous baseline before a retry. |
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

## Current limitations

- Multi-face frames are now treated as ambiguous; the system pauses rather than assuming the largest face is the driver. Real camera behaviour still needs laptop verification.
- Calibration returns HTTP 422 when eye regions are not detected. Failed recalibration clears the previous baseline.
- When the tab becomes hidden, webcam monitoring stops. Emergency polling pauses while hidden and the queue refreshes when visible. Browser push/background alerts are not provided.
- Common authentication errors and Driver Safety event labels have Hindi translations. Unknown server messages and some module labels may still be English.
- Face detection runs on the server's main loop and a slow computer may delay other requests.
- Real webcam accuracy, eyewear/lighting robustness and 4 GB laptop performance are not measured.

## Automated test coverage

The Driver Safety tests cover timing/escalation, frame gaps, calibration invalidation, multi-face ambiguity, event pagination, ownership, restart handling, oversized uploads and frame privacy. GitHub Actions runs the test matrix on Windows and Ubuntu. Check the latest workflow result before treating this branch as green.

Earlier cloud/browser checks are not evidence of real-webcam accuracy or performance on the target laptop.

## Manual checks on the laptop (not testable here)

1. Start the camera and allow permission. The camera light turns on.
2. Ensure only one person is visible. Sit centred and click Calibrate. Calibration should fail if eyes are not visible.
3. Leave the frame for 3 s. Expect a "face not visible" event and a short tone.
4. Close your eyes for 6 s. Expect a medium and then a high event. It may not trigger with glasses or poor light.
5. Move well to one side for 3 s. Expect an attention cue.
6. Click Stop. The camera light turns off.
7. Put a second person in frame. Monitoring should pause rather than selecting the largest face.
8. Hide the browser tab. Webcam monitoring should stop; when the tab becomes visible, refresh the Emergency queue.
9. Watch Task Manager for CPU and RAM during 10 minutes of monitoring. Record results in docs/LOW_RESOURCE_PERFORMANCE_TEST.md.

Do this only while stationary, never while driving.
