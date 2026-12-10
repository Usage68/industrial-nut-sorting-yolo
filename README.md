# Industrial Nut Sorting with YOLO11 Segmentation

**Graduation team project | Mechatronics Engineering | Hanoi University of Science and Technology | July 2025**

An industrial computer vision prototype that classifies metal nuts by size and defect category, tracks them on a conveyor, and connects AI inference to a desktop operator interface and Siemens S7-1200 PLC control. The project covers the full applied AI workflow, from dataset preparation to model training and hardware integration.

**Tech stack:** Python · OpenCV · NumPy · YOLO11n-seg · ByteTrack · PySide6 / Qt Designer · QThread · Snap7 · Siemens S7-1200 · TIA Portal

> This repository is a portfolio archive of a university team project. The screenshots, test images and metrics are from the original July 2025 work. The application and hardware have not been rerun for this portfolio release. The dataset, model checkpoints and full PLC project are not included.

## Project overview

The goal was to automate the sorting of nuts on a conveyor. A camera supplies frames to a Python application, which performs instance segmentation and object tracking. When an eligible object enters the activation zone, the software determines a classification event and can send a signal to the PLC. The PLC combines classification signals with sensor inputs to control pneumatic actuators.

<p align="center">
  <img src="experiments/exp_17_7_2025/val_batch1_pred.jpg" alt="Original validation prediction examples">
</p>

<p align="center">
  <em>Saved validation predictions from 17 July 2025; not an independent test or a new live demonstration.</em>
</p>

## Desktop application (HMI)

I designed the Windows operator interface using Qt Designer and implemented its application logic in Python with PySide6. The interface was intended to let users configure and operate the sorting system without changing source code.

<p align="center">
  <img src="docs/images/main-window-designer.png" alt="Original main window design in Qt Designer">
</p>

<p align="center">
  <em>Original main-window design screenshot from the project report (Figure 27). This is a design-time view, not a screenshot of live inference.</em>
</p>

| Module | Functionality |
| --- | --- |
| Camera | Camera selection, resolution settings, image capture and video recording |
| PLC | Connection configuration using IP, rack and slot; connection status |
| Conveyor | Start/stop commands and configured PLC addresses |
| Classification | Load/configure a model, select recorded video for test mode, start/stop classification |
| Display and results | Camera/video preview, cropped object ROI, result information and application logs |

### Configurable model and PLC mapping

<p align="center">
  <img src="docs/images/settings-dialog-designer.png" alt="Original classification settings dialog" width="352">
</p>

<p align="center">
  <em>Original settings-dialog design from the project report (Figure 41).</em>
</p>

The settings dialog supports selecting the model, mapping class IDs to PLC data-block addresses and display colors, setting a default sending address, and configuring the tracker ID/reset behavior. Camera handling and classification use `QThread` workers in the original code.

## Computer vision pipeline

```mermaid
flowchart TD
    A[Camera or recorded video] --> B[YOLO11 instance segmentation]
    B --> C[ByteTrack object tracking]
    C --> D[Activation zone and class logic]
    D --> E[PySide6 interface and logs]
    D --> F[Snap7 PLC communication]
    F --> G[Siemens S7-1200]
    H[Conveyor sensors] --> G
    G --> I[Pneumatic sorting actuators]
```

### 1. Dataset preparation and polygon preprocessing

Images were collected from recorded video, annotated with object polygons, and organized into YOLO-format training and validation datasets. Metal nuts have internal openings, which require special care when representing an object using a single polygon contour.

I implemented a preprocessing approach that identifies nested polygons, aligns the contour orientations, finds the closest pair of vertices and bridges the inner and outer contours. The resulting polygon can be rasterized into a mask that retains the internal opening.

<p align="center">
  <img src="docs/images/polygon-bridging.png" alt="Original polygon merging illustration">
</p>

<p align="center">
  <img src="docs/images/polygon-mask.png" alt="Original contour and binary mask visualization">
</p>

<p align="center">
  <em>Original preprocessing illustrations from the project report (Figures 9 and 10).</em>
</p>

See [`polygon_merge.py`](data_handle/Handle_Polygon_with_holes/polygon_merge.py) and [`Tools.py`](data_handle/Handle_Polygon_with_holes/Tools.py).

### 2. Instance segmentation

Two YOLO11n-seg experiments were conducted on Google Colab using a T4 GPU. The second archived dataset contains 681 images across five classes. Training and validation curves, saved predictions and configuration files are preserved in `experiments/`.

### 3. Object tracking and sorting events

<p align="center">
  <img src="docs/images/tracking-example.png" alt="Original tracked M14 nut near the activation line">
</p>

<p align="center">
  <em>Original tracking example from the project presentation (slide 9), showing class M14, Track ID 20 and the horizontal activation line.</em>
</p>

ByteTrack associates detections across frames. The application checks whether the center of a detected bounding box is inside a narrow band around the horizontal center of the image, uses a set of processed track IDs to reduce repeated triggers, and returns class information for downstream handling.

### 4. Industrial PLC integration

The application communicates with a Siemens S7-1200 PLC through Snap7. In the original prototype, PLC Ladder logic combines the classification events with sensor signals and uses FIFO queues to coordinate pneumatic sorting actions as objects move along the conveyor. The full PLC project is not included in this archive.

## My Contributions

This graduation project was developed by a two-member team. I was responsible for the entire computer vision pipeline, AI model development, desktop application, and PLC programming.

My contributions included:

- Image collection, annotation, dataset preprocessing and splitting.
- Polygon preprocessing for objects with internal holes.
- YOLO11 instance segmentation training, evaluation and model selection.
- Object tracking with ByteTrack and track-ID-based classification logic.
- Python application development using OpenCV, NumPy and PySide6; GUI design with Qt Designer and multithreading with QThread.
- Python–PLC communication using Snap7 and Siemens S7-1200 Ladder programming.
- System installation and practical testing.

My teammate was responsible for mechanical design and electrical wiring.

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

<p align="center">
  <img src="experiments/exp_17_7_2025/results.png" alt="Historical training and validation curves">
</p>

### Confusion matrix

<p align="center">
  <img src="experiments/exp_17_7_2025/confusion_matrix.png" alt="Historical confusion matrix">
</p>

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

1. Rebuild a reproducible training and inference environment and record a fresh desktop application demo.
2. Audit original capture groups and split by source before augmentation.
3. Evaluate on unseen captures and test multiple simultaneous sorting events.

## Attribution

University team project, July 2025. Historical UI and polygon images are extracted from `Project_RP_DATN.docx`; the tracking screenshot is from `Slide.pptx` (slide 9). The figures and saved experiment outputs are presented as archival evidence, not newly generated results. Public distribution requires permission from the relevant project contributors. No license for redistribution is asserted by this archive; third-party libraries retain their respective licenses.
