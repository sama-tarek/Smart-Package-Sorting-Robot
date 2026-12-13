
import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from cv_bridge import CvBridge

from sort_pkg.camera import Camera


class CameraNode(Node):

    def __init__(self):

        super().__init__('camera_node')

        # Camera configuration
        self.declare_parameter('camera_source', '0')

        source = self.get_parameter(
            'camera_source'
        ).value

        if source.isdigit():
            source = int(source)

        self.camera = Camera(source)

        self.bridge = CvBridge()

        # Publisher
        self.publisher = self.create_publisher(
            Image,
            '/camera/image_raw',
            10
        )

        # Capture every 0.1 seconds
        self.timer = self.create_timer(
            0.1,
            self.publish_frame
        )

        self.get_logger().info(
            'Camera Node Started!'
        )

    def publish_frame(self):

        frame = self.camera.get_frame()

        if frame is None:
            self.get_logger().warning(
                'Cannot receive frame'
            )
            return

        ros_image = self.bridge.cv2_to_imgmsg(
            frame,
            encoding='bgr8'
        )

        ros_image.header.stamp = (
            self.get_clock().now().to_msg()
        )

        ros_image.header.frame_id = 'camera_frame'

        self.publisher.publish(ros_image)

    def destroy_node(self):

        self.camera.release()

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = CameraNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
