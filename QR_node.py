
import json

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from std_msgs.msg import String

from cv_bridge import CvBridge

from sort_pkg.qr_detection import QRDetector


class QRDetectionNode(Node):

    def __init__(self):

        super().__init__('qr_detection_node')

        self.bridge = CvBridge()
        self.qr_detector = QRDetector()

        # Subscribe to camera images
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        # Publish package information
        self.publisher = self.create_publisher(
            String,
            '/package/info',
            10
        )

        # Prevent repeatedly publishing the same QR
        self.last_package_id = None
        self.missing_frames = 0

        self.get_logger().info(
            'QR Detection Node Started!'
        )

    def image_callback(self, msg):

        try:
            frame = self.bridge.imgmsg_to_cv2(
                msg,
                desired_encoding='bgr8'
            )

        except Exception as error:
            self.get_logger().error(str(error))
            return

        package_info = self.qr_detector.detect_qr(frame)

        if package_info is None:

            self.missing_frames += 1

            if self.missing_frames >= 10:
                self.last_package_id = None

            return

        self.missing_frames = 0

        package_id = package_info['package_id']

        if package_id == self.last_package_id:
            return

        self.last_package_id = package_id

        message = String()
        message.data = json.dumps(package_info)

        self.publisher.publish(message)

        self.get_logger().info(
            f"QR detected: {package_id}"
        )


def main(args=None):

    rclpy.init(args=args)

    node = QRDetectionNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
