import rclpy
from std_msgs.msg import String
from rclpy.node import Node
class SigmaNode(Node):
    def __init__(self):
        super().__init__('sigma_node')
        self.get_logger().info('SigmaNode has been started.')
        self.publisher = self.create_publisher(String, 'arm_commands', 10)
        self.create_timer(1.0, self.timer_callback)
    def timer_callback(self):
        msg = String()
        msg.data = 'Move to 90 degrees!'
        self.publisher.publish(msg)
        self.get_logger().info('Publishing to network: "%s"' % msg.data)
def main(args=None):
    rclpy.init(args=args)
    sigma_node = SigmaNode()
    rclpy.spin(sigma_node)
    sigma_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()