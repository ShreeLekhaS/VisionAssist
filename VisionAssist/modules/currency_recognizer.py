import os
from ultralytics import YOLO


class CurrencyRecognizer:
    def __init__(self, model_path="models/currency_best.pt", conf_threshold=0.6):
        self.model = None
        self.conf_threshold = conf_threshold
        if os.path.exists(model_path):
            self.model = YOLO(model_path)

    def recognize(self, frame):
        if self.model is None:
            return None  # Custom currency model weights not loaded yet

        results = self.model(frame, conf=self.conf_threshold, verbose=False)[0]
        if not results.boxes:
            return None

        # Return highest-confidence currency prediction
        best_box = max(results.boxes, key=lambda b: float(b.conf[0]))
        cls_id = int(best_box.cls[0])
        label = self.model.names[cls_id]
        conf = float(best_box.conf[0])
        return {"denomination": label, "confidence": conf}
