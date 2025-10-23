from ultralytics import YOLO

# Load the smallest model (Nano)
model = YOLO("yolov8n.pt")

# Train the model fast (for testing)
model.train(
    data= r"C:/Users/Anou/Desktop/oui/data/dataset/data.yaml",  # Your data.yaml path
    epochs=1,           # Fewer epochs = faster
    imgsz=416,          # Smaller image = faster
    batch=8,
    name="fast_debug",  # Name for run folder
    val=False,          # Skip validation to go faster
    mosaic=0.0,         # Turn off augmentations
    hsv_h=0, hsv_s=0, hsv_v=0,
) 
