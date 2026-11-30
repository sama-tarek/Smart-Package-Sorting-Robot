import cv2

from camera import Camera
from qr_detection import QRDetector
from decision import prepare_package_data

# 1. Camera configuration
camera_url = "http://192.168.1.2:8080/video"


# 2. Initialize components
cam = Camera(camera_url)
qr_detector = QRDetector()


# 3. System state
system_state = "WAITING_FOR_PACKAGE"


try:

    while True:

        # 4. Get frame from camera
        frame = cam.get_frame()

        if frame is None:
            print("Cannot receive frame")
            break

        # 5. Detect QR
        package_info = qr_detector.detect_qr(frame)

        # 6. Process package
        if system_state == "WAITING_FOR_PACKAGE":

            if package_info is not None:

                package_data = prepare_package_data(package_info)

                if package_data is None:
                    print("Invalid package information!")

                else:

                    print("\nPackage Detected!")

                    print("Package ID:", package_data["package_id"])
                    print("Destination:", package_data["destination"])
                    print("Selected Box:", package_data["selected_box"])

                    print("-------------------------")

                    system_state = "PROCESSING_PACKAGE"

        # 7. Display system state
        cv2.putText(
            frame,
            system_state,
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # 8. Display instructions
        if system_state == "PROCESSING_PACKAGE":

            cv2.putText(
                frame,
                "Press D when robot finishes",
                (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 255),
                2
            )

        # 9. Display video
        cv2.imshow("QR Robotic Sorting System", frame)

        # 10. Keyboard controls
        key = cv2.waitKey(1) & 0xFF

        if key == ord('d') or key == ord('D'):

            if system_state == "PROCESSING_PACKAGE":

                print("\nRobot Finished!")
                print("Ready for next package.")

                system_state = "WAITING_FOR_PACKAGE"

        elif key == ord('q'):
            break


finally:

    # 11. Release resources
    cam.release()
    cv2.destroyAllWindows()
