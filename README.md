# VisionAssist: Context-Aware Static and Dynamic Object Understanding for Visually Impaired People

An AI-powered visual assistance system designed to help visually impaired people understand their surroundings through real-time object detection, object tracking, text recognition, contextual information and voice feedback.

## 📌 Project Overview

Visually impaired people often face challenges in identifying nearby objects, understanding their surroundings, reading visible text and recognizing everyday items independently.

**VisionAssist** aims to address these challenges using computer vision and deep learning techniques. The system captures real-time video through a webcam, identifies objects, tracks their movement, estimates their relative proximity and provides meaningful audio feedback.

It also includes text recognition using OCR and an experimental Indian currency recognition module.

## 🎯 Objectives

- Identify objects in the surrounding environment in real time.
- Understand static and dynamic objects using object detection and tracking.
- Provide contextual information about object position, movement and approximate proximity.
- Recognize visible text using Optical Character Recognition (OCR).
- Convert detected information into voice feedback.
- Recognize supported Indian banknote denominations.

## ✨ Key Features

### 1. Static Object Detection
- Uses YOLO11n for real-time object detection.
- Identifies objects present in the camera frame.
- Displays bounding boxes and object labels.

### 2. Dynamic Object Tracking
- Uses YOLO tracking with ByteTrack.
- Maintains object tracking IDs across video frames.
- Estimates horizontal movement direction, such as moving left or right.

### 3. Context-Aware Understanding
- Generates contextual descriptions based on detected objects.
- Estimates approximate proximity using bounding-box height.
- Provides information such as very near, near and far away.
- Uses object position to provide contextual voice feedback.

### 4. Text Recognition
- Uses EasyOCR to recognize visible English text.
- Applies image preprocessing to improve text recognition.
- Filters low-confidence and repeated text.
- Announces recognized text through voice output.

### 5. Indian Currency Recognition
- Uses a trained YOLO11n classification model.
- Supports six Indian banknote denominations:
  - ₹10
  - ₹20
  - ₹50
  - ₹100
  - ₹200
  - ₹500
- Uses a center-region camera capture approach.
- Provides the predicted denomination through voice feedback.

### 6. Voice Assistance
- Uses pyttsx3 for text-to-speech conversion.
- Announces detected objects, contextual information, recognized text and currency predictions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLO11n | Object detection |
| ByteTrack | Object tracking |
| OpenCV | Camera access and image processing |
| EasyOCR | Text recognition |
| PyTorch | Deep learning framework |
| Ultralytics | YOLO model implementation |
| NumPy | Numerical and image operations |
| pyttsx3 | Voice assistance |

## 🏗️ System Architecture

```text
             Webcam Input
                  |
                  v
          Image Acquisition
                  |
                  v
          Frame Processing
                  |
          +-------+-------+
          |               |
          v               v
    YOLO Detection      EasyOCR
          |               |
          v               v
    Object Tracking   Text Recognition
          |               |
          v               |
   Context Generation     |
          |               |
          +-------+-------+
                  |
                  v
             Voice Output
                  |
                  v
          User Assistance
```

**Additional module:**

```text
         Webcam Frame
               |
               v
       Center Region Crop
               |
               v
     Currency Classification
               |
               v
      Denomination Prediction
               |
               v
          Voice Output
```

## 📂 Project Structure

```text
VisionAssist/
│
├── main.py
├── camera.py
├── context.py
├── ocr.py
├── tracking.py
├── voice.py
├── currency.py
├── camera_currency_test.py
│
├── models/
│   └── yolo11n.pt
│
├── currency_dataset/
│
├── currency_cls_dataset/
│
├── runs/
│   └── classify/
│       └── runs/
│           └── currency/
│               └── yolo11n_cls_test/
│                   └── weights/
│                       └── best.pt
│
├── requirements.txt
└── README.md
```

*Note: The folder structure may vary depending on where model weights and datasets are stored.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11
- Webcam
- Windows, Linux or macOS
- Internet connection for initial package installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/dhanamoni/VisionAssist-Context-Aware-Static-and-Dynamic-Object-Understanding-for-Visually-Impaired-People.git
```

### Step 2: Navigate to the Project

```bash
cd VisionAssist-Context-Aware-Static-and-Dynamic-Object-Understanding-for-Visually-Impaired-People
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install ultralytics opencv-python easyocr numpy pyttsx3
```

Install a compatible PyTorch build if it is not installed automatically.

### Step 5: Add the Required Model Weights

Ensure the following trained model files are available at their expected paths:

- `models/yolo11n.pt`
- `runs/classify/runs/currency/yolo11n_cls_test/weights/best.pt`

The currency classification weights may need to be obtained separately if they are not included in the repository.

### Step 6: Run VisionAssist

```bash
python main.py
```

For the separate webcam currency recognition test:

```bash
python camera_currency_test.py
```

## 🎮 Controls

| Key | Function |
|---|---|
| C | Recognize currency in the center camera region (currency test or integrated version) |
| Q | Exit the camera application |

## 📊 Currency Classification Results

The trained currency classification model was evaluated on a validation dataset containing 360 images across six denominations.

| Evaluation Metric | Result |
|---|---:|
| Top-1 Accuracy | 99.17% |
| Top-5 Accuracy | 100% |

These results represent performance on the prepared validation dataset. Real-world performance may vary depending on lighting, image quality, banknote orientation and background.

## 🔬 Applications

- Assistive technology for visually impaired people.
- Real-time environmental awareness.
- Object identification and tracking.
- Reading printed text and labels.
- Recognition of supported Indian currency denominations.
- Voice-based interaction with surroundings.

## 🚀 Future Enhancements

- Improve contextual understanding using advanced vision-language models.
- Integrate obstacle detection and more reliable distance measurement.
- Improve recognition under different lighting and camera conditions.
- Add support for more Indian currency denominations and other currencies.
- Develop a lightweight mobile application.
- Explore wearable camera integration, such as smart glasses.
- Improve voice interaction with multilingual support.
- Add more robust banknote localization and recognition in complex scenes.

## ⚠️ Limitations

- Object distance is currently estimated using bounding-box size and is not an actual physical distance measurement.
- Object movement direction is estimated from horizontal changes in tracked object positions.
- Currency classification works on a cropped camera region and does not independently locate banknotes in a complete scene.
- Currency predictions are not a banknote authenticity or counterfeit detection system.
- Performance depends on camera quality, lighting, processing power and model accuracy.

## 👩‍💻 Project Information

**Project Name:** VisionAssist: Context-Aware Static and Dynamic Object Understanding for Visually Impaired People

**Domain:** Artificial Intelligence and Machine Learning

**Technologies:** Python, YOLO11n, OpenCV, EasyOCR, PyTorch and Computer Vision.

**GitHub Repository:** [VisionAssist](https://github.com/dhanamoni/VisionAssist-Context-Aware-Static-and-Dynamic-Object-Understanding-for-Visually-Impaired-People)


**VisionAssist – Making the Surrounding World More Understandable Through AI.**
