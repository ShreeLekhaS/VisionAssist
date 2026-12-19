import cv2
from modules.camera import CameraStream
from modules.tracker import ObjectTracker
from modules.ocr_reader import OCRReader
from modules.currency_recognizer import CurrencyRecognizer
from modules.voice_feedback import VoiceFeedback


def draw_detections(frame, tracked_objects):
    for obj in tracked_objects:
        x1, y1, x2, y2 = obj["bbox"]
        label = f"#{obj['id']} {obj['label']} ({obj['position']})"
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 0), 2)
        cv2.putText(
            frame,
            label,
            (x1, max(20, y1 - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 200, 0),
            2,
        )


def main():
    voice = VoiceFeedback()
    camera = None

    try:
        camera = CameraStream(source=0)
        tracker = ObjectTracker(model_path="yolov8n.pt", conf_threshold=0.5)
        ocr = OCRReader(languages=("en",))
        currency = CurrencyRecognizer(model_path="models/currency_best.pt")

        voice.speak("VisionAssist started. Press R to read text, C for currency, or Q to quit.")

        while True:
            frame = camera.read_frame()
            if frame is None:
                voice.speak("Camera feed interrupted.")
                break

            # Dynamic object detection & tracking
            tracked_objects, announcements = tracker.track(frame)
            draw_detections(frame, tracked_objects)

            if announcements:
                voice.speak(", ".join(announcements[:2]))

            cv2.imshow("VisionAssist Prototype", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("r"):
                voice.speak("Reading text.", interrupt=True)
                text = ocr.read_text(frame)
                if text:
                    print(f"[OCR] {text}")
                    voice.speak(text)
                else:
                    voice.speak("No clear text detected.")

            elif key == ord("c"):
                voice.speak("Checking currency.", interrupt=True)
                result = currency.recognize(frame)
                if result:
                    msg = f"Detected {result['denomination']}"
                    print(f"[Currency] {msg} ({result['confidence']:.2f})")
                    voice.speak(msg)
                else:
                    voice.speak("Currency model not loaded or no note detected.")

            elif key == ord("q"):
                voice.speak("Shutting down VisionAssist.", interrupt=True)
                break

    except RuntimeError as err:
        print(err)
        voice.speak("Unable to access the camera. Please check your connection.")
    finally:
        if camera is not None:
            camera.release()
        voice.stop()


if __name__ == "__main__":
    main()
