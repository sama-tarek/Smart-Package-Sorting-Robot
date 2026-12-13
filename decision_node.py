
import json

import rclpy
from rclpy.node import Node

from std_msgs.msg import String

from sort_pkg.decision import prepare_package_data


class DecisionNode(Node):

    def __init__(self):

        super().__init__('decision_node')

        # Subscribe to package information
        self.subscription = self.create_subscription(
            String,
            '/package/info',
            self.package_callback,
            10
        )

        # Publish selected destination
        self.publisher = self.create_publisher(
            String,
            '/package/decision',
            10
        )

        self.get_logger().info(
            'Decision Node Started!'
        )

    def package_callback(self, msg):

        try:
            package_info = json.loads(msg.data)

        except json.JSONDecodeError:
            self.get_logger().error(
                'Invalid package JSON'
            )
            return

        package_data = prepare_package_data(
            package_info
        )

        if package_data is None:

            self.get_logger().warning(
                'Invalid package information!'
            )
            return

        output = String()
        output.data = json.dumps(package_data)

        self.publisher.publish(output)

        self.get_logger().info(
            f"Package {package_data['package_id']} "
            f"-> {package_data['selected_box']}"
        )


def main(args=None):

    rclpy.init(args=args)

    node = DecisionNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
