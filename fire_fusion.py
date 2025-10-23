import torch
import cv2
from sensors import MWIR, LWIR, UVGasSensor# Your sensor libs
import argparse

# Add at the top
parser = argparse.ArgumentParser()
parser.add_argument('--mode', choices=['real', 'sim'], default='sim')
parser.add_argument('--dataset', type=str, default='test_kabylie')
args = parser.parse_args()

class FireDetector:
    def __init__(self, mode='sim'):
        if mode == 'sim':
            from sensors.simulated import MockMWIR, MockUVGas  # Create these
            self.mwir = MockMWIR()
            self.uv_gas = MockUVGas()
        else:
            from sensors import MWIR, UVGasSensor  # Real sensors
            self.mwir = MWIR()
            self.uv_gas = UVGasSensor()
class FireDetector:
    def __init__(self):
        self.yolo = YOLO("models/algeria_fire_v8n.pt")
        self.mwir = MWIR(port="/dev/ttyACM0")  # FLIR Boson
        self.uv_gas = UVGasSensor()

    def detect(self):
        # Get synchronized data
        rgb = get_camera_frame()  # 640x640 numpy array
        mwir_temp = self.mwir.get_max_temp()
        uv, co2 = self.uv_gas.read()
        
        # YOLO Detection
        yolo_results = self.yolo(rgb)
        fire_conf = yolo_results[0].boxes.conf.max().item()
        
        # Algeria-Specific Validation
        is_fire = (
            fire_conf > 0.65 and 
            mwir_temp > 150 and 
            (uv > 0.1 or co2 > 450)
        )
        
        return {
            'fire': is_fire,
            'location': self._triangulate(yolo_results),
            'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }