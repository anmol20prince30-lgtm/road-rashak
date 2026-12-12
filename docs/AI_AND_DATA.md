# AI and Data Strategy

## 1. Model candidates

Models are candidates to benchmark—not guaranteed accuracy claims.

| Task | Baseline | Notes |
|---|---|---|
| Road object detection | YOLO11n / YOLO26n or RT-DETR small | Tune on local classes and camera quality |
| Tracking | ByteTrack / OC-SORT | Maintain track identity through occlusion |
| Helmet / rider count | Dedicated detector + person-to-bike association | Helmet is a small object; triple riding needs temporal association |
| ANPR | Plate detector + PaddleOCR | Confidence threshold and manual review |
| Pothole | YOLO segmentation / DeepLabV3+ | IMU and repeat GPS reports provide corroboration |
| DMS | MediaPipe Face Landmarker + temporal rules | IR camera, local inference and camera-fit checks |
| ADAS | Detector + tracker + lane segmentation | Conservative TTC; radar improves range/closing speed |
| Risk prediction | Poisson/negative-binomial + LightGBM/XGBoost | Exposure adjustment and geographical/time holdouts |
| Crash candidate | Transparent sensor-fusion rules first | Validate against bumps, braking and drops |

## 2. Indian road dataset strategy

Start with the India Driving Dataset (IDD) from IIIT Hyderabad. It provides 10,000 images and 34 classes from 182 drive sequences. It is a useful starting point, not a substitute for footage from the target camera locations.

Collect additional lawfully sourced and consented local data for:
- one/two/three-rider motorcycles, helmets, scarves and pillion overlap;
- auto-rickshaws, e-rickshaws, cycles, carts and tractors;
- pedestrians, cyclists, cattle and dogs;
- trucks, buses, roadside vendors and construction zones;
- faded/missing lane markings, wrong-way travel and crowded junctions;
- night, rain, fog, glare, blur, occlusion and waterlogging.

Create a written label guide. Split train/validation/test by camera and date, not adjacent random frames, to avoid leakage.

## 3. Evaluation

Report per-class precision, recall, F1 and confusion matrices. Evaluate by day/night, rain/dry, camera, road type, vehicle class and occlusion. For legal evidence, use a high-precision candidate threshold and mandatory human review. For speed, compare against a calibrated reference and publish absolute error; omit uncalibrated estimates from enforcement.

For potholes, compare predicted clusters with physical inspection and measure location error and duplicate rate. For DMS, measure sensitivity, specificity and false alerts/hour across glasses, lighting and camera displacement. For crash SOS, measure missed events and false triggers/hour across potholes, harsh braking, bumps and benign handling.

## 4. Data governance

Record source, collection permission, purpose, licence, annotation version and retention for every dataset. Limit access to identifiable plates/faces. Keep DMS video local by default. Separate training data from live evidence. Maintain model cards with known limits and rollback version. Review all relevant privacy/data protection obligations before pilot collection.

## 5. Licensing

Check code, model weights, training data and deployment-runtime licences independently. Ultralytics YOLO models use AGPL-3.0 by default; closed-source commercial/embedded deployment may require an Enterprise licence. Decide the project's open-source/commercial licensing model before adopting a detector.
