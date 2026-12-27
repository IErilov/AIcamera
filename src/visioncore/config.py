import cv2
import ultralytics
from detection.detection_AIcam import AICamera
import time

def check_system():
    print("-----------------------------------------")
    print(f"OpenCV: {cv2.__version__}")
    print(f"Ultralitics: {ultralytics.__version__}\n")
    print("System: 200 Ok")
    print("-----------------------------------------")
    return f"OpenCV: {cv2.__version__}\n Ultralitics: {ultralytics.__version__}\n\n System: 200 Ok"

def start():
    check_system()
    time.sleep(5)
    AICamera()

start()