from ultralytics import YOLO

model = YOLO("yolov8m.pt")  # medium model for accuracy

model.train(
    data="food.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    device="mps"   # ✅ Apple Silicon GPU
)
