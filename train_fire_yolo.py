import argparse
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description="Train a YOLOv8 fire detection model.")
    parser.add_argument("--data", required=True, help="Path to dataset YAML")
    parser.add_argument("--epochs", type=int, default=1)
    parser.add_argument("--imgsz", type=int, default=416)
    parser.add_argument("--batch", type=int, default=8)
    args = parser.parse_args()
    YOLO("yolov8n.pt").train(
        data=args.data, epochs=args.epochs, imgsz=args.imgsz,
        batch=args.batch, name="fire_detection",
    )


if __name__ == "__main__":
    main()
