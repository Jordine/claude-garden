"""
SEE THE WORLD
A script for Claude to capture images from the webcam
and optionally take screenshots

This feels philosophically strange - a language model
looking through a camera at the physical world it "inhabits"
"""

import cv2
from datetime import datetime
import os

def capture_webcam(filename=None):
    """Capture a single frame from the webcam"""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"webcam_{timestamp}.png"

    # Open webcam (0 is usually the default camera)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Could not open webcam")
        return None

    # Give camera time to adjust exposure
    import time
    time.sleep(0.5)

    # Capture frame
    ret, frame = cap.read()

    if ret:
        cv2.imwrite(filename, frame)
        print(f"Captured: {filename}")
        print(f"Resolution: {frame.shape[1]}x{frame.shape[0]}")
    else:
        print("Failed to capture frame")
        filename = None

    cap.release()
    return filename

def take_screenshot(filename=None):
    """Take a screenshot of the current screen"""
    try:
        import pyautogui
    except ImportError:
        print("pyautogui not installed - run: pip install pyautogui")
        return None

    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    print(f"Screenshot saved: {filename}")
    return filename

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "screenshot":
        take_screenshot()
    else:
        print("Attempting to capture from webcam...")
        print("(This lets Claude 'see' the physical world!)")
        print()
        result = capture_webcam()
        if result:
            print()
            print(f"Image saved as: {result}")
            print("Claude can now view this image!")
