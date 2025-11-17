import cv2
import time
from ultralytics import YOLO
from tracker import track_objects
from assigner import assign_dock
from utils import classify_truck_by_shape
from alert import voice_alert

truck_data = {}  

# Load YOLO model
model = YOLO("yolov8n.pt")

# Load truck video
cap = cv2.VideoCapture(r"C:\Users\Admin\Downloads\8764-214077340_small.mp4")

# Tracker memory
detected_trucks = {}
dock_assignments = {}
alerted_ids = set()
last_known_center = {}

# Parameters
WAIT_TIME = 120  # seconds
MOVEMENT_THRESHOLD = 20


def distance(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


while True:
    ret, frame = cap.read()
    if not ret:
        print("✅ Video stream ended.")
        break

    results = model(frame)[0]
    detections = []

    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        w, h = x2 - x1, y2 - y1

        truck_type = classify_truck_by_shape(w, h)
        if truck_type:
            detections.append(([x1, y1, w, h], conf, "truck"))

    tracks = track_objects(detections, frame)

    for track in tracks:
        if not track.is_confirmed():
            continue

        tid = track.track_id
        l, t, r, b = track.to_ltrb()
        cx, cy = int((l + r) / 2), int((t + b) / 2)
        width, height = int(r - l), int(b - t)

        truck_type = classify_truck_by_shape(width, height)
        if not truck_type:
            continue

        if tid in last_known_center and distance(last_known_center[tid], (cx, cy)) > 60:
            continue
        last_known_center[tid] = (cx, cy)

        if tid not in dock_assignments:
            dock = assign_dock(tid, truck_type)
            dock_assignments[tid] = dock
            print(f"🟢 Truck {tid} ({truck_type}) ARRIVED → {dock}")

        now = time.time()
        if tid not in detected_trucks:
            detected_trucks[tid] = {'time': now, 'position': (cx, cy)}
        else:
            prev = detected_trucks[tid]
            elapsed = now - prev['time']
            dx = abs(cx - prev['position'][0])
            dy = abs(cy - prev['position'][1])
            moved = dx > MOVEMENT_THRESHOLD or dy > MOVEMENT_THRESHOLD

            if not moved and elapsed > WAIT_TIME and tid not in alerted_ids:
                print(f"🚨 Truck {tid} idle for {int(elapsed)}s → Alert {dock_assignments[tid]}")
                voice_alert(f"Truck {tid} has been idle for {int(elapsed)} seconds at {dock_assignments[tid]}")
                alerted_ids.add(tid)

            truck_data[tid] = {
                "id": tid,
                "type": truck_type,
                "dock": dock_assignments[tid],
                "position": (cx, cy),
                "idle_time": int(elapsed),
                "alert": tid in alerted_ids
            }

            print("📤 Sent to API:", truck_data[tid])

        # Draw on screen
        cv2.rectangle(frame, (int(l), int(t)), (int(r), int(b)), (0, 255, 0), 2)
        cv2.putText(frame, f"Truck {tid} ({truck_type})", (int(l), int(t) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.putText(frame, f"{dock_assignments[tid]}", (int(l), int(b) + 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    cv2.imshow("Truck Monitor", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
