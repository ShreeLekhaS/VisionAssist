# VisionAssist

**VisionAssist** is a modular computer vision prototype designed to provide accessible environmental information for visually impaired people. Instead of relying solely on on-screen visuals, it processes live camera input using Python, OpenCV, and YOLO-based models to support static object detection, dynamic object tracking, optical character recognition (OCR), currency recognition, and queued voice feedback.
<img width="1344" height="756" alt="draw" src="https://github.com/user-attachments/assets/c33073bc-c831-4236-814a-0d50d6674348" />

## Key Features

- **Static & Dynamic Object Understanding:** Detects supported objects and tracks their IDs and positions across video frames. Provides spatial cues such as `on your left`, `ahead`, and `on your right`, with announcement cooldowns to avoid repetitive voice feedback.
- **Text Recognition (OCR):** Extracts printed text from preprocessed grayscale camera frames using EasyOCR when triggered.
- **Currency Recognition:** Provides a modular custom YOLO detection interface for recognizing supported currency denominations when trained model weights are available.
- **Non-Blocking Voice Feedback:** Uses a background thread and queue with `pyttsx3` to deliver speech output without interrupting video capture.
- **Modular Architecture:** Separates camera handling, object detection, tracking, OCR, currency recognition, and speech synthesis for independent testing and future upgrades.

## Project Structure

```text
VisionAssist/
│
├── main.py
├── requirements.txt
│
└── modules/
    ├── __init__.py
    ├── camera.py              # OpenCV camera stream and cleanup
    ├── detector.py            # Static YOLO object detection
    ├── tracker.py             # Dynamic object tracking and spatial cues
    ├── ocr_reader.py          # EasyOCR text extraction
    ├── currency_recognizer.py # Optional custom YOLO currency recognition
    └── voice_feedback.py      # Queued text-to-speech worker
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Camera input and image processing |
| YOLO | Object detection and tracking |
| EasyOCR | Text recognition |
| PyTorch | Deep learning model support |
| pyttsx3 | Text-to-speech conversion |
| Threading & Queue | Non-blocking voice feedback |

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd VisionAssist
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Optional Currency Model Setup

To enable currency recognition, place the custom trained YOLO model weights at:

```text
models/currency_best.pt
```

Currency recognition is optional and requires the corresponding trained model weights.

## Usage

Run the application using:

```bash
python main.py
```

### Keyboard Controls

| Key | Function |
|---|---|
| `r` | Capture the current frame, perform OCR, and speak the detected text. |
| `c` | Run currency recognition on the current frame and announce the result. |
| `q` | Stop speech output, release the camera, and exit the application. |

**Note:** On the first run, public model weights (such as `yolov8n.pt`) and EasyOCR language files may download automatically if they are not already available locally.

## Evaluation Summary

The following prototype metrics represent the reported evaluation results.

| Metric | Result |
|---|---:|
| Accuracy | 90% |
| Precision | 93% |
| Recall | 92% |

### Key Inferences

- Supports real-time object detection and tracking.
- Provides spatial information about detected objects.
- Extracts printed text through OCR.
- Delivers voice feedback using a non-blocking speech queue.
- Uses a modular design that supports independent component improvements.

*Note: These are reported prototype metrics. Their reliability depends on the evaluation dataset, test conditions, and measurement methodology.*

## Limitations & Safety Note

VisionAssist is an assistive technology prototype and is not a replacement for a white cane, guide dog, or other established mobility aids.

- Detection performance depends on lighting conditions, camera quality, object orientation, and model reliability.
- OCR accuracy may vary depending on text size, clarity, font, and image quality.
- Currency recognition requires custom-trained model weights.
- The system may produce false detections or fail to recognize certain objects.
- Spatial cues are estimates and should not be treated as guaranteed navigation instructions.

**Safety Disclaimer:** VisionAssist does not guarantee obstacle avoidance or safe navigation in every environment. Users should continue to rely on established mobility aids and appropriate safety practices.

## Future Enhancements

- Improve object detection and tracking accuracy.
- Extend support for additional currency denominations.
- Enhance OCR performance under different lighting conditions.
- Integrate more advanced contextual scene understanding.
- Optimize real-time processing for resource-constrained devices.

---

**VisionAssist – Making environmental awareness more accessible through computer vision and voice assistance.**
