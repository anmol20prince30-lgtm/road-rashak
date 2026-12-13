# Real-world AI validation and licensing checklist

**Current repository state:** model setup instructions are present, but ONNX weights are not bundled. Without a semantic model, OpenCV estimates motion regions/density only. That fallback does not identify vehicles, riders, helmets or violations.

## Capability status

| Capability | Current status | Required evidence before claiming it works |
|---|---|---|
| Motion-region estimate | Implemented | Describe only as motion/density estimation. |
| Vehicle/person candidates | Optional ONNX path | Verify exact model, class map, inference output and real road footage. |
| Wrong-way candidate | Rule-based tracked-position candidate | Lane calibration, real footage, stable tracking and human review. |
| Helmet violation | Not supplied by generic COCO model | Specialist no_helmet class, labelled data, evaluation and human review. |
| Triple riding | Not supplied by generic COCO model | Specialist triple_riding class or validated person-to-motorcycle association over time. |
| Driver Safety | Experimental Haar face/eye-region and face-position cues | Real webcam evaluation across light, eyewear, camera position and multiple people; not a drowsiness diagnosis. |

## Real-road evaluation protocol

1. Record model/version, SHA-256, input size, class-label order and runtime.
2. Obtain footage lawfully; record source, camera/date, consent or legal basis, licence and retention. Blur identifiable plates/faces when unnecessary.
3. Create a label guide; have a second reviewer independently label a subset and resolve disagreements.
4. Split by source video, camera and collection date. Never split neighbouring frames from the same video across train/test.
5. Report per-class precision, recall, F1, confusion matrix, false positives/minute and missed events. Break down by day/night, weather, blur, occlusion and camera angle.
6. Record thresholds/model versions and keep a held-out test set untouched until final evaluation.
7. Never report synthetic sample results as road-level accuracy; include sample size and limitations with each metric.

## Licensing checklist

Before redistributing a model, record the upstream repository and exact release/commit, code licence, model-weight source and redistribution terms, runtime/dependency licences, dataset licences, attribution and source-disclosure obligations. Check whether the combined deployment conflicts with the project's distribution plan.

The optional YOLOv5 instructions in models/README.md identify AGPL-3.0 and require Ultralytics credit. Re-check the exact release and all included files before distributing. This checklist is not legal advice.

## Required evidence

- [ ] Actual model file and checksum recorded.
- [ ] Exact class list checked against each UI feature.
- [ ] Real road footage obtained with permission.
- [ ] Test split separated by recording/camera.
- [ ] Per-class metrics and confusion matrix saved.
- [ ] False-positive and missed-event examples reviewed.
- [ ] Model outputs, human-reviewed candidates and simulations remain distinct.
- [ ] Licence/attribution review completed.
