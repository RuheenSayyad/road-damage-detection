from ultralytics import YOLO
model = YOLO("yolov8n.pt")
results=model.predict(source="test_images/road.jpg",save=True)
print("Detection Completed!")
