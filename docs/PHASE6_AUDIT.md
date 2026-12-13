# Phase 6 Audit: Emergency Response

Audit date: 13 December 2026. Branch: `feature/software-hackathon-mvp`.

**Overall result: PASS for the offline simulation. No real emergency service is connected.**

Coordinates, hospital, route, distance, ETA and ambulance movement are all fictional. Nothing contacts ERSS, police or an ambulance.

## Requirements

| Requirement | Status | Where | Notes |
|---|---|---|---|
| Manual SOS | PASS | `raise_manual_sos` | Uses the selected demo zone. |
| Simulated impact | PASS | `simulate_impact` | Simulation only; no crash sensor. |
| Server-enforced cancellation window | PASS | `cancel_alert` | A driver cannot cancel after 10 s. |
| Auto confirmation after timeout | PASS | `_auto_confirm_expired` | Applied whenever alerts, statistics or exports are next read. |
| Police/Admin permissions | PASS | `_require_police_or_admin` | Checked for every route and role. |
| Dispatch, cancel, resolve | PASS | action routes | Each change happens once. |
| History | PASS | `emergency_actions` | |
| Route and map | PASS (simulated) | `renderEmergencyMap` | Drawn offline. |
| ETA and distance | PASS (fixed demo values) | `DEMO_ZONES` | ETA does not count down. |
| Error handling | PASS | frontend and API | Warns when the list may be out of date. |
| Duplicate-alert prevention | PASS | `_create_alert` | One active alert per reporter and type. |

## Findings and fixes

| Severity | Finding | Fix |
|---|---|---|
| High | Parallel requests dispatched one alert up to 6 times. | Check and change run in one write transaction. |
| High | Each SOS press created another alert (duplicate prevention missing). | The active alert is returned instead. |
| Medium | Admin statistics and CSV showed expired alerts as still awaiting confirmation. | Timeout is applied before reading. |
| Medium | A lost connection left a stale list without warning. | A message appears after 3 failed refreshes. |
| Low | Manual SOS ignored the selected zone. | It is now sent. |
| Low | Old active alerts could drop off a long list. | Active alerts are listed first. |
| Low | A resolved alert said "Dispatch a confirmed alert". | Says the alert is closed. |

## Still open (low)

- There is no background scheduler or push notification. A browser timer is not a real-world alarm.
- A hidden tab stops refreshing and catches up when it becomes visible.

- The ambulance animation loops and never "arrives".
- Police are not notified by sound; the list refreshes only while their workspace is open.
- Some alert text from the server may stay in English in the Hindi interface.
- Any registered Driver account can raise a demo SOS.

## Tests

See [Phase 7 Audit](PHASE7_AUDIT.md#tests-run); both phases were tested together.
