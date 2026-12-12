# ROS 2 1-DOF Robotic Arm Controller

A ROS 2 and Gazebo simulation of a 1-DOF robotic arm (hopefully soon-to-be physical). The arm performs a continuous 0° to 180° sweep.

## Repository Structure

```text
robotic-arm-controller/
├── README.md
└── src/
    └── arm_control/
        ├── arm_control/
        │   ├── __init__.py
        │   ├── motor.py          # Subscribes to degree commands, publishes radians to Gazebo
        │   ├── py.typed
        │   └── sigma.py          # Generates 0°–180° sweep commands (5°/sec)
        ├── launch/
        │   └── arm.launch.py     # Launch configuration
        ├── resource/
        │   └── arm_control
        ├── test/
        ├── worlds/
        │   └── arm_world.sdf     # 1-DOF arm SDF model & JointPositionController plugin
        ├── package.xml
        ├── setup.cfg
        └── setup.py
```

## Prerequisites & Installation

- **ROS 2** (with ros_gz_sim and ros_gz_bridge)
- **Gazebo Sim**

Clone the repository into your ROS 2 workspace src/ folder and build the arm_control package:

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone [https://github.com/Gekaras/robotic-arm-controller.git](https://github.com/Gekaras/robotic-arm-controller.git)

cd ~/ros2_ws
colcon build --symlink-install --packages-select arm_control
source install/setup.bash
```

## Launching & Testing

Start Gazebo with the arm world:

```bash
gz sim -r ~/ros2_ws/src/robotic-arm-controller/src/arm_control/worlds/arm_world.sdf
```

Start the ROS–Gazebo bridge and control nodes in a separate terminal:

```bash
source ~/ros2_ws/install/setup.bash
ros2 run ros_gz_bridge parameter_bridge /arm_joint_cmd@std_msgs/msg/Float64]gz.msgs.Double &
ros2 run arm_control motor &
ros2 run arm_control controller
```

## Inspecting

```bash
# Verify publisher/subscriber connection on the bridged topic
ros2 topic info /arm_joint_cmd

# List active Gazebo topics
gz topic -l
```

## Key Parameters

- **Sweep range & step (sigma.py):** 0.0° to 180.0° in 5.0° increments (1.0 Hz)
- **Joint limits (arm_world.sdf):** 0.0 to 3.15 rad (0° to ~180°)
- **PID gains (JointPositionController):** p_gain: 120.0, i_gain: 1.0, d_gain: 8.0

## Future Improvements

- **Single-Command Launch (arm.launch.py):** Start Gazebo, the bridge, and both ROS 2 nodes with a single ros2 launch command.
- **Multi-DOF Arm (3-DOF):** Expand arm_world.sdf from a single shoulder joint to a rotating base, shoulder, and elbow with independent JointPositionController plugins.
- **Closed-Loop Joint Feedback:** Bridge Gazebo's JointStatePublisher (sensor_msgs/msg/JointState) back to ROS 2 so the controller can monitor actual joint angles and detect when a target pose is reached.
- **Interactive Manual Control:** Add keyboard teleoperation or rqt_publisher slider control alongside the automated 0°–180° sweep in sigma.py.
- **End-Effector & Grasping:** Attach a simple 2-finger gripper link and target objects in Gazebo to test basic pick-and-place routines.
- **URDF/Xacro & MoveIt 2:** Port the SDF model to Xacro with ros2_control and MoveIt 2 for inverse kinematics and trajectory planning.
- **Physical Mechanical Build:** Design and 3D-print custom links, mounts, and joint brackets matching the simulated arm's dimensions and mass limits.
- **Real Actuator Integration:** Replace the Gazebo bridge in motor.py with a micro-ROS interface to drive real servo/stepper motors on Arduino.

