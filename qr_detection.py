import cv2
import json


class QRDetector:

    def __init__(self):
        self.detector = cv2.QRCodeDetector()

    def detect_qr(self, frame):

        # Check if frame exists
        if frame is None:
            return None

        # Detect and decode QR
        data, bbox, _ = self.detector.detectAndDecode(frame)

        if not data:
            return None

        # Parse JSON data
        try:
            package_info = json.loads(data)

        except json.JSONDecodeError:
            print("Invalid QR: JSON format error")
            return None

        # Check data type
        if not isinstance(package_info, dict):
            print("Invalid QR: Data must be a JSON object")
            return None

        # Validate required fields
        if "package_id" not in package_info:
            print("Invalid QR: Missing package_id")
            return None

        if "destination" not in package_info:
            print("Invalid QR: Missing destination")
            return None

        # Validate package ID
        package_id = package_info["package_id"]

        if not isinstance(package_id, str) or not package_id.strip():
            print("Invalid QR: package_id must be a non-empty string")
            return None

        # Validate destination
        destination = package_info["destination"]

        if destination not in ["A", "B", "C"]:
            print("Invalid QR: Unknown destination")
            return None

        # Draw QR boundary
        if bbox is not None:

            points = bbox.reshape(-1, 2).astype(int)

            cv2.polylines(
                frame,
                [points],
                True,
                (0, 255, 0),
                3
            )

        return package_info
