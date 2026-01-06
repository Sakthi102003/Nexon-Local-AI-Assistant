
import cv2
import pyautogui
import os
import time
from utils.logger import log

class Eyes:
    def __init__(self):
        self.temp_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "temp_vision.jpg")

    def see_screen(self):
        """Capture screenshot and save to temp file."""
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(self.temp_path)
            log.info("Screenshot captured.")
            return self.temp_path
        except Exception as e:
            log.error(f"Screenshot failed: {e}")
            return None

    def see_camera(self):
        """Capture webcam image and save to temp file."""
        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                log.error("Could not open webcam.")
                return None
            
            # Allow camera to warm up
            time.sleep(0.5)
            ret, frame = cap.read()
            cap.release()
            
            if ret:
                cv2.imwrite(self.temp_path, frame)
                log.info("Webcam image captured.")
                return self.temp_path
            else:
                log.error("Failed to capture frame.")
                return None
        except Exception as e:
            log.error(f"Camera failed: {e}")
            return None

eyes = Eyes()
