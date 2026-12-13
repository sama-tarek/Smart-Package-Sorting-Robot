
import json
import time
import threading

import rclpy
from rclpy.node import Node

from std_msgs.msg import String

import serial
import serial.serialutil


class RobotControlNode(Node):

    def __init__(self):
        super().__init__('robot_control_node')

        # Parameters
        self.declare_parameter('serial_port', '/dev/ttyACM0')
        self.declare_parameter('baud_rate', 9600)
        self.declare_parameter('simulation', False)
        self.declare_parameter('command_timeout', 60.0)

        self.simulation = self.get_parameter(
            'simulation'
        ).value

        self.timeout = float(self.get_parameter(
            'command_timeout'
        ).value)

        self.active_package = None
        self.start_time = None

        self.arduino = None
        self.serial_lock = threading.Lock()

        # Connect to Arduino
        if not self.simulation:
            port = self.get_parameter(
                'serial_port'
            ).value

            baud = self.get_parameter(
                'baud_rate'
            ).value

            try:
                self.arduino = serial.Serial(
                    port=port,
                    baudrate=baud,
                    timeout=0.05,
                    write_timeout=2
                )

                # Arduino resets when serial opens
                time.sleep(2)

                self.arduino.reset_input_buffer()

                self.get_logger().info(
                    f'Connected to Arduino on {port}'
                )

            except serial.SerialException as error:
                raise RuntimeError(
                    f'Could not connect to Arduino: {error}'
                )

        # Receive sorting commands
        self.subscription = self.create_subscription(
            String,
            '/robot/command',
            self.command_callback,
            10
        )

        # Publish robot status
        self.publisher = self.create_publisher(
            String,
            '/robot/status',
            10
        )

        # Monitor Arduino feedback
        self.timer = self.create_timer(
            0.05,
            self.check_robot_status
        )

        self.get_logger().info(
            'Robot Control Node Started!'
        )

    # ------------------------------------------------
    # Receive commands from ROS
    # ------------------------------------------------

    def command_callback(self, msg):

        if self.active_package is not None:
            self.get_logger().warning(
                'Robot is already processing a package'
            )
            return

        try:
            package_data = json.loads(msg.data)

        except json.JSONDecodeError:
            self.get_logger().error(
                'Invalid JSON command'
            )
            return

        package_id = package_data.get('package_id')
        selected_box = package_data.get('selected_box')

        # Map destinations to Arduino commands
        commands = {
            'BOX_A': 'A',
            'BOX_B': 'B',
            'BOX_C': 'C'
        }

        if not isinstance(package_id, str) or not package_id.strip():
            self.get_logger().error('Invalid package ID')
            return

        if selected_box not in commands:
            self.get_logger().error(
                f'Unknown destination: {selected_box}'
            )
            return

        command = commands[selected_box]

        self.active_package = package_id
        self.start_time = time.monotonic()

        self.get_logger().info(
            f'Starting package {package_id} -> {selected_box}'
        )

        if self.simulation:
            self.get_logger().info(
                f'SIMULATION: Executing command {command}'
            )
            return

        try:
            with self.serial_lock:
                self.arduino.write(
                    (command + '\n').encode('utf-8')
                )
                self.arduino.flush()

            self.get_logger().info(
                f'Sent command {command} to Arduino'
            )

        except serial.SerialException as error:
            self.get_logger().error(
                f'Serial communication error: {error}'
            )
            self.publish_status('FAILED')
            self.clear_active_package()

    # ------------------------------------------------
    # Read Arduino feedback
    # ------------------------------------------------

    def check_robot_status(self):

        if self.active_package is None:
            return

        # Simulation mode
        if self.simulation:

            if time.monotonic() - self.start_time >= 3:
                self.finish_package()

            return

        # Command timeout
        if time.monotonic() - self.start_time > self.timeout:

            self.get_logger().error(
                'Robot operation timed out'
            )

            self.publish_status('FAILED')
            self.clear_active_package()
            return

        try:
            with self.serial_lock:

                while self.arduino.in_waiting > 0:

                    response = self.arduino.readline().decode(
                        'utf-8',
                        errors='ignore'
                    ).strip()

                    if not response:
                        continue

                    self.get_logger().info(
                        f'Arduino: {response}'
                    )

                    if response == 'ACK':
                        self.get_logger().info(
                            'Arduino accepted the command'
                        )

                    elif response == 'DONE':
                        self.finish_package()
                        return

                    elif response.startswith('ERROR'):
                        self.get_logger().error(response)
                        self.publish_status('FAILED')
                        self.clear_active_package()
                        return

        except serial.SerialException as error:
            self.get_logger().error(
                f'Arduino communication lost: {error}'
            )

            self.publish_status('FAILED')
            self.clear_active_package()

    # ------------------------------------------------
    # Finish sorting
    # ------------------------------------------------

    def finish_package(self):

        if self.active_package is None:
            return

        self.get_logger().info(
            f'Finished sorting package {self.active_package}'
        )

        self.publish_status('DONE')
        self.clear_active_package()

    # ------------------------------------------------
    # Publish status
    # ------------------------------------------------

    def publish_status(self, status):

        message = String()

        message.data = json.dumps({
            'package_id': self.active_package,
            'status': status
        })

        self.publisher.publish(message)

    # ------------------------------------------------
    # Clear package
    # ------------------------------------------------

    def clear_active_package(self):

        self.active_package = None
        self.start_time = None

    # ------------------------------------------------
    # Shutdown
    # ------------------------------------------------

    def destroy_node(self):

        if self.arduino is not None:

            if self.arduino.is_open:
                self.arduino.close()

                self.get_logger().info(
                    'Arduino serial connection closed'
                )

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = None

    try:
        node = RobotControlNode()
        rclpy.spin(node)

    except (RuntimeError, serial.SerialException) as error:
        print(f'Robot node error: {error}')

    except KeyboardInterrupt:
        pass

    finally:

        if node is not None:
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
