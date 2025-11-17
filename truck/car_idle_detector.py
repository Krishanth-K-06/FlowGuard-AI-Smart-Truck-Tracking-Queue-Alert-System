# car_idle_detector.py

import cv2
import time
import numpy as np
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# Shared dictionary for backend API
car_data = {}

# Load YOLOv8 model
model = YOLO("yolov8m.pt")

# DeepSORT tracker
tracker = DeepSort(max_age=10, n_init=3, max_cosine_distance=0.4)

# Use video or webcam feed
cap = cv2.VideoCapture(r"C:\Users\Admin\Downloads\106722-673786473_small (online-video-cutter.com).mp4")
# For webcam: cap = cv2.VideoCapture(0)

WAIT_TIME_LIMIT = 3  # seconds
IOU_DISTANCE = 40     # pixels

car_seen_time = {}
alerted_ids = set()
car_positions = {}

def is_duplicate(track_id, new_pos):
    for tid, pos in car_positions.items():
        if tid == track_id:
            continue
        dist = np.linalg.norm(np.array(pos) - np.array(new_pos))
        if dist < IOU_DISTANCE:
            return True
    return False

def run_car_detection():
    while True:
        ret, frame = cap.read()

        # 🚫 Stop the loop when video ends
        if not ret:
            print("Video playback finished.")
            break

        results = model(frame)[0]
        detections = []

        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls_id]
            if label == "car" and conf > 0.5:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                detections.append(([x1, y1, x2 - x1, y2 - y1], conf, label))

        tracks = tracker.update_tracks(detections, frame=frame)

        for track in tracks:
            if not track.is_confirmed():
                continue

            track_id = track.track_id
            l, t, r, b = track.to_ltrb()
            cx, cy = int((l + r) / 2), int((t + b) / 2)

            if is_duplicate(track_id, (cx, cy)):
                continue

            car_positions[track_id] = (cx, cy)
            current_time = time.time()

            if track_id not in car_seen_time:
                car_seen_time[track_id] = current_time
            else:
                wait_time = current_time - car_seen_time[track_id]
                is_alert = False

                if wait_time >= WAIT_TIME_LIMIT and track_id not in alerted_ids:
                    print(f"🚨 ALERT: Car ID {track_id} idle for {int(wait_time)}s")
                    alerted_ids.add(track_id)
                    is_alert = True

                car_data[track_id] = {
                    "id": track_id,
                    "position": (cx, cy),
                    "idle_time": int(wait_time),
                    "alert": is_alert or (track_id in alerted_ids)
                }

        # 🖼️ Optional live view
        cv2.imshow("Car Monitor", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("User exited.")
            break

    cap.release()
    cv2.destroyAllWindows()

# ✅ Run detection directly
if __name__ == "__main__":
    run_car_detection()
