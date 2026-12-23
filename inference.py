import argparse
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description="Run fire detection with trained YOLO weights.")
    parser.add_argument("--weights", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--conf", type=float, default=0.1)
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    model = YOLO(args.weights)
    for result in model(args.source, show=args.show, save=True, conf=args.conf):
        print("Detected classes:", result.names)
        print("Boxes:", result.boxes.xyxy)
        print("Class indices:", result.boxes.cls)


if __name__ == "__main__":
    main()
