from ultralytics import YOLO
import cv2

# Load YOLOv8 model (use 'yolov8n.pt', 'yolov8s.pt', etc.)
model = YOLO("yolov8n.pt")  # or yolov8s.pt for better accuracy

# Load your image
image_path = "crowd.jpg"
image = cv2.imread(r"C:\Users\Admin\Desktop\big-crowd-people-colorful-massive-sit-event-125917558.webp")

# Run inference
results = model(image)[0]  # Get first result

# Count number of 'person' class detections (class ID 0 in COCO)
person_count = 0
for box in results.boxes:
    cls_id = int(box.cls[0])  # Get class id
    if cls_id == 0:  # COCO class ID for person
        person_count += 1

print(f"Number of people detected: {person_count}")
