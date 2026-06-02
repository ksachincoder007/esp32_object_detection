from ultralytics import YOLO
import cv2
import requests
import numpy as np

# Load YOLO model
model = YOLO("models/yolov8n.pt")

url = "http://192.168.137.20/capture"

while True:
    try:
        response = requests.get(url, timeout=5)

        img_array = np.frombuffer(response.content, np.uint8)

        frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

        if frame is None:
            continue

        results = model(frame)

        annotated_frame = results[0].plot()

        cv2.imshow("ESP32-CAM Object Detection", annotated_frame)

        if cv2.waitKey(1) == 27:  # ESC
            break

    except Exception as e:
        print("Error:", e)

cv2.destroyAllWindows()