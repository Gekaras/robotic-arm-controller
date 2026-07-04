import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SigmaNode(Node):
    def __init__(self):
        super().__init__('sigma_node')
        self.get_logger().info('SigmaNode has been started.')
        self.publisher = self.create_publisher(Float64, 'arm_commands', 10)
        self.create_timer(1.0, self.timer_callback)
        self.currentangle = 0.0
        self.change = 5.0

    def timer_callback(self):
        msg = Float64()
        self.currentangle += self.change

        if self.currentangle > 180.0:
            self.currentangle = 180.0
            self.change = -5.0
        elif self.currentangle < 0.0:
            self.currentangle = 0.0
            self.change = 5.0

        msg.data = self.currentangle
        self.publisher.publish(msg)
        self.get_logger().info('Publishing to network: %.2f' % msg.data)


def main(args=None):
    rclpy.init(args=args)
    sigma_node = SigmaNode()
    rclpy.spin(sigma_node)
    sigma_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()