

from ultralytics import YOLO

# Load your trained model (update path if needed)
model = YOLO(r"C:\Users\Anou\Desktop\oui\fire_detect\runs/detect/fast_debug30/weights/best.pt")  # or best.pt if it exists

# Inference source (image or folder)
source = "C:/Users/Anou/Desktop/A.jpg"  # or a folder with multiple images

# Run inference
results = model(source, show=True, save=True, conf=0.1)


# Print results
for r in results:
    print("Detected classes:", r.names)
    print("Boxes:", r.boxes.xyxy)
    print("Class indices:", r.boxes.cls)
