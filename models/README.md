# Optional Traffic Model

Road Rakshak does **not** bundle model weights by default. The app is designed to remain lightweight, and model weights can have separate licensing and download requirements.

## Quick option for the demo (Windows)

Run `get_traffic_model.bat` from the project folder, then restart the app. It downloads YOLOv5n (about 4 MB) from the official Ultralytics release and checks its SHA-256. YOLOv5 is licensed **AGPL-3.0**: check that this fits your event's rules, credit Ultralytics, and do not commit the file.

With it, the app can produce COCO person/vehicle class candidates and rule-based wrong-way candidates. This model path has **not been measured on representative real-road footage**, so no road-level accuracy claim is supported. It still has **no helmet or triple-riding classes**. To go back to motion fallback, delete `models/traffic.onnx`.

## Enable a local ONNX object detector

1. Obtain an ONNX object-detection model whose licence permits your project use.
2. Ensure it has a YOLOv5-style output (N x 85) or YOLOv8-style output (N x (4 + class_count)) with class scores and 640-pixel square input compatibility.
3. Place it at `models/traffic.onnx`, or set `ROADRAKSHAK_TRAFFIC_MODEL` to its full path.
4. Restart Road Rakshak and open Traffic Monitoring. The Model Status panel reports whether OpenCV DNN loaded the model on CPU.

Windows PowerShell example:

```powershell
$env:ROADRAKSHAK_TRAFFIC_MODEL = "C:\RoadRakshakModels\traffic.onnx"
# Optional: specify class labels in the exact order used during model training.
$env:ROADRAKSHAK_TRAFFIC_LABELS = "person,bicycle,car,motorcycle,bus,truck"
```

When `ROADRAKSHAK_TRAFFIC_LABELS` is omitted, the app assumes the standard 80-class COCO label order.

## Which events can the model support?

- Standard COCO object models can identify classes such as person, bicycle, car, motorcycle, bus and truck.
- Wrong-way movement is a **rule-based candidate** derived from tracked vehicle centres and the configured expected lane direction. It must be human-reviewed.
- Helmet-violation candidates require a specialist model that exposes a `no_helmet` class.
- Triple-riding candidates require a specialist model that exposes a `triple_riding` class.
- A generic COCO model does not contain helmet-violation or triple-riding classes.

Class names must match the model's exact output order. Do not relabel a class to a different meaning.

## No model installed

Without a compatible ONNX model, the app falls back to OpenCV background subtraction. It estimates moving image regions and can show a rough density indicator. It **does not identify vehicles, people, helmets or riders**, and it does not produce semantic violation detections.

Synthetic scenario buttons are labelled as simulated demo events. They are not model predictions.

## Performance notes

- Processing runs locally on the CPU.
- Large input frames are reduced to a maximum side of 960 pixels for analysis.
- The pipeline samples frames rather than processing every frame.
- A maximum of 180 frames is sampled for one upload.
- The initial upload limit is 40 MB.
- Results depend on the camera angle, lighting, motion blur, model, and road scene. This is a hackathon prototype, not an enforcement-grade traffic system.
