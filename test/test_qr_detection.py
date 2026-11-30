import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

import cv2
from qr_detection import QRDetector
from camera import Camera


camera_url = "http://192.168.1.2:8080/video"

cam = Camera(camera_url)
qr_detector = QRDetector()

last_package_id = None

try:

    while True:

        frame = cam.get_frame()

        if frame is None:
            break

        # Detect QR Code
        package_info = qr_detector.detect_qr(frame)

        if package_info is not None:

            package_id = package_info["package_id"]

            if package_id != last_package_id:

                print("QR Code Detected!")
                print("Package ID:", package_id)
                print("Destination:", package_info["destination"])
                print("----------------------")

                last_package_id = package_id

        else:
            last_package_id = None

        cv2.imshow("QR Detection Test", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cam.release()
    cv2.destroyAllWindows()
