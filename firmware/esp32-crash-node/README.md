# ESP32 Crash/SOS Node — Bench Prototype

## Purpose
A bench/controlled-rig demonstrator that combines an ESP32, six-axis IMU, GNSS, physical SOS/cancel buttons and local buzzer/LED. It sends a common Road Rakshak event to a test receiver when a crash candidate is confirmed.

## Suggested hardware
- ESP32 or ESP32-S3 development board
- MPU6050 or better automotive-suitable IMU for later validation
- GNSS receiver and antenna
- 4G LTE modem with supported bands/SIM
- SOS and cancel buttons, buzzer, LED
- Fused and protected DC-DC supply for eventual vehicle integration

## Firmware state machine
`NORMAL → CRASH_CANDIDATE → COUNTDOWN → CONFIRMED → QUEUED/SENT`

A cancel action during countdown sets `CANCELLED`. An explicit SOS button bypasses the countdown. Use UUID event IDs, monotonic sequence numbers, UTC/time-quality fields and a persistent offline queue. Retry with backoff and do not delete an event until the server acknowledges it.

## Safety
- Test on a bench or controlled non-vehicle rig; never stage a real crash.
- An MPU6050 threshold alone is not a crash detector. Evaluate bumps, potholes, hard braking, drops and ordinary handling.
- Do not connect to airbags or safety-critical CAN lines.
- The prototype is not an emergency-certified product. Use a mock dispatch receiver; do not send test incidents to 112.
