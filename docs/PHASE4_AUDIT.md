# Phase 4 Audit — AI Traffic Monitoring (13 December 2026)

**Result: PARTIAL.** Upload, processing and review work. Helmet and triple-riding detection are **not available**: no model for them exists in this project.

## Feature status
| Requirement | Status |
|---|---|
| Upload validation, formats, 40 MB limit | Pass after fix |
| Processing, CPU/RAM | Pass on a cloud Linux machine (peak about 330 MB with YOLOv5n); not measured on the target laptop |
| Video preview | MP4/WebM; AVI and MKV show a message instead |
| ONNX loading and compatibility | Pass with YOLOv5n after fix; YOLOv8 layout covered by unit test only |
| Person and vehicle detection | Optional model (`get_traffic_model.bat`); checked on still photos, not measured for accuracy |
| Wrong-way driving | Rule on tracked vehicles; needs the model; tested with scripted and synthetic motion, not real road footage |
| Helmet violation, triple riding | Missing (simulated scenarios only) |
| Human review of candidates | Pass |

## Fixed
- A vehicle could inherit another's old track and be reported as wrong-way.
- One rider seen in several frames produced several candidates, with a made-up confidence.
- Images were stretched into the model input; they are now letterboxed.
- Any loadable ONNX file was reported as a working detector; outputs are now verified.
- Unreadable files were accepted, and a video with no frames "completed".
- Several videos could be processed at once; they now run one at a time.
- Videos longer than the 180-sample limit were cut without saying so.

## False positives and negatives
- Motion fallback counts anything that moves (shadows, camera shake, people) and can merge or split vehicles.
- Sampling is every 0.5 s; fast vehicles can be missed or tracked as two.
- Wrong-way assumes a fixed camera and one travel direction for the whole frame. Two-way roads will raise false candidates.
- Small, distant, occluded or night-time objects are often missed by YOLOv5n.
- The bundled sample clips are synthetic drawings; the real model detects nothing in them.

## Still to run
- [ ] Your own fixed-camera traffic clip on the target laptop, with and without the model.
