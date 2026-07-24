from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8s.pt")

def detect(image_path):

    results = model(image_path)

    result = results[0]

    image = result.plot()

    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    output_path = "outputs/result.jpg"

    cv2.imwrite(output_path, image)

    counts = {}

    for box in result.boxes:

        cls = int(box.cls[0])

        name = model.names[cls]

        if name in counts:
            counts[name] += 1
        else:
            counts[name] = 1

    return output_path, counts