
import cv2
import json
import serial
import time

# ---------------- CONFIGURATION ----------------

CAMERA_URL = "http://192.168.1.17:8080/video"

# Change this if your Arduino currently uses another COM port
ARDUINO_PORT = "COM10"

BAUD_RATE = 9600

# ---------------- ARDUINO CONNECTION ----------------

print("Connecting to Arduino...")

arduino = serial.Serial(
    port=ARDUINO_PORT,
    baudrate=BAUD_RATE,
    timeout=1
)

time.sleep(2)
arduino.reset_input_buffer()

print("Arduino connected!")

# ---------------- CAMERA ----------------

cap = cv2.VideoCapture(CAMERA_URL)
detector = cv2.QRCodeDetector()

if not cap.isOpened():
    print("ERROR: Cannot open camera")
    arduino.close()
    raise SystemExit

print("Camera started!")
print("Show a package QR code to the camera.")
print("Press Q to quit.")

# ---------------- SEND COMMAND ----------------

def send_to_arduino(destination):

    command = f"TEST {destination}\n"

    print(f"\nSending to Arduino: {command.strip()}")

    arduino.write(command.encode())
    arduino.flush()

    print("Waiting for robotic arm...")

    start_time = time.time()
    timeout = 180

    while time.time() - start_time < timeout:

        response = arduino.readline().decode(
            errors="ignore"
        ).strip()

        if response:
            print("Arduino:", response)

            if response == "DONE":
                print("Sorting completed!")
                return True

            if response.startswith("ERROR"):
                print("Arduino reported an error!")
                return False

    print("TIMEOUT: Arduino did not finish in time.")
    return False


# ---------------- QR SCANNING ----------------

waiting_for_qr_to_disappear = False
last_package = None

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera frame unavailable")
        break

    data, points, _ = detector.detectAndDecode(frame)

    if data:

        if not waiting_for_qr_to_disappear:

            try:
                package = json.loads(data)

                package_id = package["package_id"]
                destination = package["destination"].upper()

                if destination not in ["A", "B", "C"]:
                    print("Invalid destination:", destination)
                    waiting_for_qr_to_disappear = True

                else:
                    print("\n--------------------------")
                    print("PACKAGE DETECTED")
                    print("Package ID:", package_id)
                    print("Destination:", destination)
                    print("--------------------------")

                    waiting_for_qr_to_disappear = True
                    last_package = package_id

                    success = send_to_arduino(destination)

                    if success:
                        print(f"{package_id} sorted into BOX {destination}")
                    else:
                        print(f"Sorting failed for {package_id}")

            except (json.JSONDecodeError, KeyError, AttributeError):
                print("Invalid QR code data")

                waiting_for_qr_to_disappear = True

        if points is not None:
            points = points.astype(int).reshape(-1, 2)
            for i in range(len(points)):
                cv2.line(
                    frame,
                    tuple(points[i]),
                    tuple(points[(i + 1) % len(points)]),
                    (0, 255, 0),
                    3
                )

    else:
        # A new scan is allowed after the QR disappears
        waiting_for_qr_to_disappear = False

    cv2.imshow("Automatic Package Sorting", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ---------------- CLEANUP ----------------

cap.release()
cv2.destroyAllWindows()
arduino.close()

print("System stopped.")
