import time
from ultralytics import YOLO


class ObjectTracker:
    def __init__(self, model_path="yolov8n.pt", conf_threshold=0.5, announce_cooldown=4.0):
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold
        self.announce_cooldown = announce_cooldown
        self.last_announced = {}  # track_id -> timestamp

    def track(self, frame):
        results = self.model.track(
            frame,
            persist=True,
            conf=self.conf_threshold,
            verbose=False,
        )[0]

        tracked_objects = []
        new_announcements = []
        now = time.time()

        if results.boxes.id is not None:
            for box, track_id in zip(results.boxes, results.boxes.id):
                cls_id = int(box.cls[0])
                label = self.model.names[cls_id]
                tid = int(track_id)
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                center_x = (x1 + x2) // 2

                # Estimate rough relative position
                frame_w = frame.shape[1]
                if center_x < frame_w / 3:
                    position = "on your left"
                elif center_x > 2 * frame_w / 3:
                    position = "on your right"
                else:
                    position = "ahead"

                tracked_objects.append({
                    "id": tid,
                    "label": label,
                    "bbox": (x1, y1, x2, y2),
                    "position": position,
                })

                # Prevent repeating the same object continuously
                if tid not in self.last_announced or (now - self.last_announced[tid]) > self.announce_cooldown:
                    self.last_announced[tid] = now
                    new_announcements.append(f"{label} {position}")

        return tracked_objects, new_announcements
