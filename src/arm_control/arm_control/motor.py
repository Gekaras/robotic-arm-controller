import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ArmMotorNode(Node):
    def __init__(self):
        super().__init__('arm_motor_node')
        self.get_logger().info('Motor Node started. Listening for commands...')
        
        self.subscription = self.create_subscription(
            String,             
            'arm_commands',       
            self.listener_callback, 
            10                   
        )
        
    def listener_callback(self, msg):
        self.get_logger().info('Motor received command: "%s" -> Activating motors!' % msg.data)


def main(args=None):
    rclpy.init(args=args)
    motor_node = ArmMotorNode()
    
    rclpy.spin(motor_node)
    
    motor_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()