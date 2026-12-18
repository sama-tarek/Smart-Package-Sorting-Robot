import cv2
from config import CAMERA_URL

def start_camera():
    camera = cv2.VideoCapture(CAMERA_URL)

    if not camera.isOpened():
        raise RuntimeError(
            "Cannot connect to phone camera. Check IP Webcam and Wi-Fi."
        )

    print("Camera connected!")
    return camera


if __name__ == "__main__":

    camera = start_camera()

    try:
        while True:
            ret, frame = camera.read()

            if not ret:
                print("Cannot read camera frame")
                break

            cv2.imshow("Robotic Sorter Camera", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()
