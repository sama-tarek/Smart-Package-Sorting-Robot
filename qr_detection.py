
import cv2
import json

camera_url = "http://192.168.1.17:8080/video"

cap = cv2.VideoCapture(camera_url)
detector = cv2.QRCodeDetector()

print("Starting QR scanner...")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot access camera")
        break

    data, points, _ = detector.detectAndDecode(frame)

    if data:
        print("\nQR CODE DETECTED!")
        print("Content:", data)

        try:
            package = json.loads(data)

            package_id = package["package_id"]
            destination = package["destination"]

            print("Package:", package_id)
            print("Destination:", destination)

        except (json.JSONDecodeError, KeyError):
            print("Invalid QR code format")

    cv2.imshow("Package QR Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
