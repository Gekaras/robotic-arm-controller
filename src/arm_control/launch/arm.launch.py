from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='arm_control',
            executable='controller',
            name='sigma_node'
        ),
        Node(
            package='arm_control',
            executable='motor',
            name='arm_motor_node'
        )
    ])
