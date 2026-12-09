# Industrial Nut Sorting with YOLO11 Segmentation

**Graduation team project | Mechatronics Engineering | July 2025**

A computer vision prototype for sorting metal nuts on a conveyor by size category and defect class. The project connects instance segmentation and object tracking to a desktop application and industrial PLC communication.

> This repository is a curated portfolio archive of a university team project. The figures and metrics below are preserved from the original July 2025 experiments. The system has not been rerun for this portfolio release. The dataset, model checkpoints and full PLC project are not included.

## Validation prediction examples

![Historical validation predictions from 17 July 2025](experiments/exp_17_7_2025/val_batch1_pred.jpg)

*Saved validation output from the original training run, not a newly recorded demonstration.*

## Technical approach

- **Instance segmentation:** Ultralytics YOLO11n-seg; masks help represent nut geometry, including internal openings.
- **Annotation preprocessing:** parent-child polygon containment checks, opposite contour orientation, nearest vertex search and contour bridging for objects with holes.
- **Object tracking:** ByteTrack associates objects with track IDs across frames; the application checks a central activation band and stores counted IDs to reduce duplicate triggers.
- **Application:** Python, OpenCV, NumPy, PySide6 and QThread for camera/video handling, model inference and the desktop interface.
- **Industrial integration:** Snap7 communication with Siemens S7-1200 PLC; the original sorting prototype uses conveyor and pneumatic actuator logic.

```mermaid
flowchart TD
    A[Camera or recorded video] --> B[YOLO11 instance segmentation]
    B --> C[ByteTrack object tracking]
    C --> D[Activation zone and class logic]
    D --> E[PySide6 interface]
    D --> F[Snap7 PLC communication]
    F --> G[Conveyor sorting mechanism]
```

## Historical training experiments

| Configuration | 16 July 2025 | 17 July 2025 |
| --- | ---: | ---: |
| Model | YOLO11n-seg | YOLO11n-seg |
| Train images | 181 | 544 |
| Validation images | 46 | 137 |
| Classes | 4 | 5 |
| Epochs completed | 100 | 80 |
| Image size | 640 | 640 |
| Batch size | 16 | 16 |
| Mask precision | 95.38% | 99.44% |
| Mask recall | 98.74% | 99.94% |
| Mask mAP@50 | 99.40% | 99.50% |
| Mask mAP@50–95 | 95.98% | 95.87% |

The values are the final-epoch **mask metrics** (`metrics/...(M)`) from the archived `results.csv` files, rounded to two decimals. They do not represent independent test-set performance or verified production accuracy. The two experiments use different datasets and class definitions, so the metrics are not a controlled head-to-head comparison.

- Experiment 1 classes: Defect, M10, M12, M14.
- Experiment 2 classes: Defect, M10, M12, M14, Nuts.

### Training curves

![Historical training and validation curves](experiments/exp_17_7_2025/results.png)

### Confusion matrix

![Historical confusion matrix](experiments/exp_17_7_2025/confusion_matrix.png)

## Source code map

| Path | Purpose |
| --- | --- |
| `CameraApp/App.py` | Desktop application entry point and UI orchestration |
| `CameraApp/Box.py` | Camera handling, model loading, tracking and PLC communication |
| `CameraApp/setting_dialog.py` | Model and classification settings |
| `CameraApp/ui/` | Qt Designer UI source files |
| `data_handle/Handle_Polygon_with_holes/` | Polygon preprocessing and visualization |
| `data_handle/` | Historical frame extraction, file handling and dataset splitting scripts |
| `experiments/` | Historical metrics, training configuration and prediction figures |

## Reproducibility and limitations

- Original scripts are retained as a historical snapshot, apart from replacing local user-directory prefixes with placeholders. The experiment configuration files also have placeholder paths.
- `data_handle/train.py` is an old detection example using `yolo11n.pt` and `coco8.yaml`; it is **not** the segmentation training script for the archived experiments. See the experiment `args.yaml` and `data.yaml` files for the actual saved settings.
- The dependency list is an unpinned inventory, not a verified environment. Running the original desktop application may require dependency/version fixes, local paths, model weights and hardware configuration. No runtime or hardware validation was performed for this archive.
- A filename-based audit of the recovered dataset found 113 frame identifiers shared across the second experiment's train and validation sets. This is a potential source-image/augmentation leakage risk, not proof of identical images. A future evaluation should group samples by original recording/frame before augmentation and use a separate held-out test set.
- The current tracking implementation returns a single classification event per frame; simultaneous crossing events need further testing and improvement.

## Next steps

1. Rebuild a reproducible segmentation training and inference environment.
2. Audit the original capture groups and re-split data before augmentation.
3. Evaluate on unseen captures and test multiple simultaneous sorting events.
4. Record a new demo when hardware or suitable test media is available.

## Attribution

University team project, July 2025. Individual contributions and permission to publish should be confirmed with the project contributors before public release. No license for redistribution is asserted by this archive. Third-party libraries retain their respective licenses.
