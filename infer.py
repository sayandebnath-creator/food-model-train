from ultralytics import YOLO
import cv2

# load pretrained or fine-tuned model
model = YOLO("yolov8n.pt")  # later: your custom food model

def detect_food(image_path):
    results = model(image_path)

    foods = []
    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            foods.append(label)

    return list(set(foods))


if __name__ == "__main__":
    print(detect_food("dataset/images/dosa food/Image_1.jpg"))