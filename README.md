# ESP32-CAM Object Detection using YOLOv8

## Overview

This project performs real-time object detection using an ESP32-CAM module and the YOLOv8 object detection model.

The ESP32-CAM captures images and serves them over Wi-Fi. A Python application running on a computer retrieves the images, performs object detection using YOLOv8, and displays the detected objects with bounding boxes and confidence scores.

## Features

* Real-time object detection
* Wireless image acquisition using ESP32-CAM
* Detection of multiple object classes
* Bounding box visualization
* Confidence score display
* Screenshot support for detected objects

## Hardware Used

* ESP32-CAM (OV3660)
* USB-to-Serial Programmer
* Wi-Fi Network
* Windows PC

## Software Used

* Python 3.11
* OpenCV
* YOLOv8 (Ultralytics)
* NumPy
* Requests

## Project Structure

ESP32_object_detection/

├── detect.py

├── models/

│   └── yolov8n.pt

├── screenshots/

├── requirements.txt

└── README.md

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Upload the ESP32-CAM camera web server sketch.
2. Connect the ESP32-CAM to Wi-Fi.
3. Update the IP address inside `detect.py`.
4. Run:

```bash
python detect.py
```

## Example Detections

* Bottle
* Chair
* Laptop
* TV
* Person
* Mobile Phone

## Future Improvements

* Object Tracking
* Face Recognition
* Person Following Robot
* Pan-Tilt Camera Tracking
* Edge AI Deployment
## Results

### Bottle Detection

![Bottle Detection](screenshots/bottle_detection.png)

### Chair Detection

![Chair Detection](screenshots/chair_detection.png)

### Laptop Detection

![Laptop Detection](screenshots/laptop_detection.png)
## Author

Sachin K

B.Tech Smart Manufacturing

IIITDM Kancheepuram
