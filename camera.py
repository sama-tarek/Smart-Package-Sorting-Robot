
import cv2


class Camera:

    def __init__(self, source):
        """
        Initialize the camera.

        source:
        - Mobile camera URL
        - USB camera index (usually 0)
        """

        self.source = source
        self.camera = cv2.VideoCapture(source)

        if not self.camera.isOpened():
            raise RuntimeError("Cannot open camera")

        # Try to reduce buffering
        self.camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        print("Camera initialized successfully!")

    def get_frame(self):
        """
        Capture and return one frame.
        """

        ret, frame = self.camera.read()

        if not ret:
            return None

        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
        
        return frame

    def release(self):
        """
        Release camera resources.
        """

        if self.camera is not None:
            self.camera.release()

        print("Camera released.")
