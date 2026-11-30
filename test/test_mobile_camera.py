import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

import cv2
from camera import Camera

# Mobile camera URL
camera_url = "http://192.168.1.2:8080/video"

# Create camera object
cam = Camera(camera_url)

while True:

    # Get frame
    frame = cam.get_frame()

    if frame is None:
        print("Cannot receive frame")
        break

    cv2.imshow("QR Sorting Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Close camera
cam.release()
cv2.destroyAllWindows()
