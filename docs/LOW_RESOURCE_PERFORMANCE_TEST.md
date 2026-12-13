# Low-resource laptop performance test

**Target:** Windows 10, 4 GB RAM, Google Chrome. **Status: NOT MEASURED on the target laptop.** CI/cloud measurements are not substitutes.

## Procedure

1. Restart Windows; close unrelated programs; connect power.
2. Open Task Manager → Performance and note available RAM, CPU and disk use.
3. Start Road Rakshak with run_road_rakshak.bat and open http://127.0.0.1:8000.
4. Leave the app idle for 3 minutes. Record RAM/CPU.
5. Upload one synthetic sample without an ONNX model. Record clip size, duration, processing time, peak RAM/CPU.
6. Optionally test one lawfully obtained real road clip under 20 MB. Record the same metrics.
7. Run the webcam cue demo for 5 minutes while stationary. Record RAM/CPU, missed frames and false cues.
8. Keep the Command Centre open and navigate between Traffic and Emergency. Do not process multiple videos simultaneously.
9. Leave the app open for 20 minutes and repeat a lightweight flow. Record memory growth and any crash.

## Results sheet

| Field | Value |
|---|---|
| Date/time | Not measured |
| Laptop CPU/model | Not measured |
| Installed RAM | 4 GB target; confirm |
| Windows build / Python / Chrome | Not measured |
| Optional ONNX model | Disabled unless stated |
| Largest clip | Not measured |
| Peak Python process memory | Not measured |
| Peak total system memory | Not measured |
| Long-run duration | Not measured |
| Crashes/errors | Not measured |
| Overall result | PENDING TARGET-LAPTOP TEST |

Use one video job at a time; start with short clips. Stop if Windows becomes unresponsive. Webcam monitoring is a stationary demo only. Do not publish a performance claim until this sheet is filled on the actual laptop.
