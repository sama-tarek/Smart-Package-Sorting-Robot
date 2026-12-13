
import json

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class SortingManagerNode(Node):

    def __init__(self):

        super().__init__('sorting_manager_node')

        self.system_state = 'WAITING_FOR_PACKAGE'
        self.active_package = None

        # Receive decisions
        self.decision_subscription = self.create_subscription(
            String,
            '/package/decision',
            self.decision_callback,
            10
        )

        # Receive robot feedback
        self.status_subscription = self.create_subscription(
            String,
            '/robot/status',
            self.status_callback,
            10
        )

        # Publish robot commands
        self.command_publisher = self.create_publisher(
            String,
            '/robot/command',
            10
        )

        # Publish system state
        self.state_publisher = self.create_publisher(
            String,
            '/system/state',
            10
        )

        self.publish_state()

        self.get_logger().info(
            'Sorting Manager Started!'
        )

    def decision_callback(self, msg):

        # Only accept a package when robot is available
        if self.system_state != 'WAITING_FOR_PACKAGE':

            self.get_logger().warning(
                'Robot is busy. Package ignored.'
            )
            return

        try:
            package_data = json.loads(msg.data)

        except json.JSONDecodeError:
            self.get_logger().error(
                'Invalid decision data'
            )
            return

        required_fields = [
            'package_id',
            'destination',
            'selected_box'
        ]

        if not all(
            field in package_data
            for field in required_fields
        ):
            self.get_logger().error(
                'Incomplete package information'
            )
            return

        package_id = package_data['package_id']
        selected_box = package_data['selected_box']

        if selected_box not in ['BOX_A', 'BOX_B', 'BOX_C']:
            self.get_logger().error(
                'Invalid destination box'
            )
            return

        if not isinstance(package_id, str) or not package_id.strip():
            self.get_logger().error(
                'Invalid package ID'
            )
            return

        # Update system state
        self.active_package = package_id
        self.system_state = 'PROCESSING_PACKAGE'

        self.publish_state()

        # Send command to robot
        command = String()
        command.data = json.dumps(package_data)

        self.command_publisher.publish(command)

        self.get_logger().info(
            f'Processing {package_id} -> {selected_box}'
        )

    def status_callback(self, msg):

        try:
            status_data = json.loads(msg.data)

        except json.JSONDecodeError:
            self.get_logger().error(
                'Invalid robot status'
            )
            return

        if self.system_state != 'PROCESSING_PACKAGE':
            return

        if status_data.get('package_id') != self.active_package:
            self.get_logger().warning(
                'Status received for a different package'
            )
            return

        status = status_data.get('status')

        if status == 'DONE':

            self.get_logger().info(
                f'Package {self.active_package} sorted successfully!'
            )

            self.system_state = 'WAITING_FOR_PACKAGE'
            self.active_package = None

        elif status == 'FAILED':

            self.get_logger().error(
                'Robot failed to sort the package'
            )

            self.system_state = 'ERROR'

        else:
            return

        self.publish_state()

    def publish_state(self):

        message = String()
        message.data = self.system_state

        self.state_publisher.publish(message)

        self.get_logger().info(
            f'System state: {self.system_state}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = SortingManagerNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
