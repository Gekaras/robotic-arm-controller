import math
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class ArmMotorNode(Node):
    def __init__(self):
        super().__init__('arm_motor_node')
        self.get_logger().info('Motor Node started. Listening for commands...')

        self.joint_pub = self.create_publisher(Float64, '/arm_joint_cmd', 10)
        self.subscription = self.create_subscription(
            Float64,
            'arm_commands',
            self.listener_callback,
            10,
        )

    def listener_callback(self, msg):
        rad = math.radians(msg.data)
        joint_msg = Float64()
        joint_msg.data = rad
        self.joint_pub.publish(joint_msg)
        self.get_logger().info(f'Motor moving to: {msg.data:.2f} deg ({rad:.3f} rad)')


def main(args=None):
    rclpy.init(args=args)
    motor_node = ArmMotorNode()
    try:
        rclpy.spin(motor_node)
    except KeyboardInterrupt:
        pass
    finally:
        motor_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
