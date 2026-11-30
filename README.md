# Stäubli TX2-60L in ROS 2

![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-blue)
![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-orange)
![MoveIt](https://img.shields.io/badge/MoveIt-2-blue)
![Python](https://img.shields.io/badge/Python-3-yellow)
![License](https://img.shields.io/badge/License-Apache_2.0-green)

Simulation and motion planning of the Stäubli TX2-60L industrial robotic manipulator using ROS 2 Jazzy, Gazebo Harmonic, ros2_control and MoveIt 2.

The robot consists of six revolute joints and can be visualized in RViz2, simulated in Gazebo and controlled through joint trajectory controllers. MoveIt 2 allows motion planning and trajectory execution, while the MoveIt Python API enables programmed movement sequences.

Additionally, an RGB-D camera is integrated into the robot to obtain visual and depth information from the simulated environment.

## Main Features

- Six-degree-of-freedom robotic manipulator.
- Robot description using URDF and Xacro.
- Robot visualization in RViz2.
- Physical simulation in Gazebo Harmonic.
- Communication between ROS 2 and Gazebo.
- Joint trajectory control using ros2_control.
- Motion planning and inverse kinematics using MoveIt 2.
- Programmed movements using MoveItPy.
- RGB-D camera integration.

## Full Repository Structure

```text
.
├── staubli_description
│   ├── CMakeLists.txt
│   ├── package.xml
│   ├── launch
│   │   └── display.launch.py
│   ├── meshes
│   │   ├── collision
│   │   └── visual
│   └── urdf
│       ├── common_colours.xacro
│       ├── common_materials.xacro
│       ├── staubli.xacro
│       └── staubli_macro.xacro
│
├── staubli_gz
│   ├── CMakeLists.txt
│   ├── package.xml
│   ├── config
│   │   └── bridge_config.yaml
│   ├── launch
│   │   └── staubli_gz.launch.py
│   ├── urdf
│   │   └── staubli_gz.urdf.xacro
│   └── worlds
│       └── MiMundo.sdf
│
├── staubli_control
│   ├── CMakeLists.txt
│   ├── package.xml
│   ├── config
│   │   └── control_manager.yaml
│   ├── launch
│   │   └── staubli_vuelvas.launch.py
│   └── urdf
│       └── staubli_control.urdf.xacro
│
├── staubli_moveit
│   ├── CMakeLists.txt
│   ├── package.xml
│   ├── config
│   │   ├── ik.yaml
│   │   ├── joint_limits.yaml
│   │   ├── moveit_py.yaml
│   │   ├── moveit_vuelvitas.yaml
│   │   └── staubli_moveit.srdf
│   ├── launch
│   │   ├── moveit.launch.py
│   │   └── moveit_py.launch.py
│   ├── rviz
│   │   └── moveit.rviz
│   └── scripts
│       └── staubli_moveit_py.py
│
├── LICENSE
└── README.md
```

## Requirements

- Ubuntu 24.04 (recommended).
- ROS 2 Jazzy.
- Gazebo Harmonic.
- RViz2.
- Xacro.
- ROS 2 Gazebo Bridge.
- ROS 2 Control.
- Gazebo ROS 2 Control.
- MoveIt 2.
- MoveItPy.
- Nav2 Common.
- Python 3.
- Colcon.

Make sure the required ROS 2 packages are installed before building the workspace.

## Getting Started

### 1. Create a ROS 2 workspace

```bash
mkdir -p ~/staubli_ws/src
cd ~/staubli_ws/src
```

### 2. Clone the repository

```bash
git clone https://github.com/santiagoLopez996/staubli_tx60L_ros2.git
```

### 3. Build the workspace

```bash
cd ~/staubli_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

### 4. Verify the packages

```bash
ros2 pkg list | grep staubli
```

The following packages should be available:

```text
staubli_description
staubli_gz
staubli_control
staubli_moveit
```

> Remember to source ROS 2 and the workspace in every new terminal.

```bash
source /opt/ros/jazzy/setup.bash
source ~/staubli_ws/install/setup.bash
```

## Package Overview

The project is divided into four ROS 2 packages. Each package implements a different stage of the robot simulation and control system.

The following package creation commands are provided as a reference for the development process. If the repository has already been cloned, it is not necessary to create the packages again.

## 1. staubli_description

This package contains the physical and kinematic description of the Stäubli TX2-60L robot.

It includes:

- Visual and collision meshes.
- URDF and Xacro files.
- Robot links and joints.
- Joint limits and inertial properties.
- Robot visualization launch file.

### Package creation

```bash
cd ~/staubli_ws/src

ros2 pkg create staubli_description \
  --build-type ament_cmake \
  --dependencies xacro robot_state_publisher \
  joint_state_publisher_gui rviz2
```

Create the required directories:

```bash
cd staubli_description
mkdir -p launch urdf meshes/visual meshes/collision
```

### Main files

| File | Description |
| --- | --- |
| `staubli.xacro` | Main robot description. |
| `staubli_macro.xacro` | Defines the robot links, joints and physical properties. |
| `common_colours.xacro` | Defines the robot colors. |
| `common_materials.xacro` | Defines the robot materials. |
| `display.launch.py` | Displays the robot in RViz2. |

### Execution

To visualize the robot in RViz2:

```bash
ros2 launch staubli_description display.launch.py
```

The robot joint positions can be modified using the Joint State Publisher GUI when enabled.

## 2. staubli_gz

This package integrates the robot into the Gazebo Harmonic simulation environment.

It includes:

- Gazebo simulation world.
- Gazebo plugins.
- ROS 2 Gazebo Bridge configuration.
- RGB-D camera sensor.
- Robot spawning launch file.

### Package creation

```bash
cd ~/staubli_ws/src

ros2 pkg create staubli_gz \
  --build-type ament_cmake \
  --dependencies staubli_description ros_gz_sim \
  ros_gz_bridge xacro nav2_common robot_state_publisher
```

Create the required directories:

```bash
cd staubli_gz
mkdir -p config launch urdf worlds
```

### Main files

| File | Description |
| --- | --- |
| `bridge_config.yaml` | Configures communication between ROS 2 and Gazebo. |
| `staubli_gz.urdf.xacro` | Includes Gazebo plugins and the camera sensor. |
| `MiMundo.sdf` | Defines the simulation environment. |
| `staubli_gz.launch.py` | Starts Gazebo and spawns the robot. |

### Execution

To launch the robot in Gazebo:

```bash
ros2 launch staubli_gz staubli_gz.launch.py
```

Press the Play button in Gazebo if the simulation starts paused.

This launch allows the robot and its sensors to be simulated without starting the joint trajectory controllers.

## 3. staubli_control

This package implements the robot joint controllers using ros2_control and gz_ros2_control.

It allows the six revolute joints to receive position commands and provides feedback about their current positions and velocities.

### Package creation

```bash
cd ~/staubli_ws/src

ros2 pkg create staubli_control \
  --build-type ament_cmake \
  --dependencies staubli_description staubli_gz \
  controller_manager joint_state_broadcaster \
  joint_trajectory_controller gz_ros2_control \
  control_msgs trajectory_msgs
```

Create the required directories:

```bash
cd staubli_control
mkdir -p config launch urdf
```

### Main files

| File | Description |
| --- | --- |
| `control_manager.yaml` | Defines the controller manager and joint controllers. |
| `staubli_control.urdf.xacro` | Defines the robot control interfaces and Gazebo control plugin. |
| `staubli_vuelvas.launch.py` | Starts Gazebo with the robot controllers. |

### Controllers

The following controllers are implemented:

| Controller | Function |
| --- | --- |
| `joint_state_broadcaster` | Publishes the current robot joint states. |
| `joint_trajectory_controller_general` | Executes trajectories for the six robot joints. |

### Execution

To launch the robot with its controllers:

```bash
ros2 launch staubli_control staubli_vuelvas.launch.py
```

Start the Gazebo simulation and verify that the controllers are active:

```bash
ros2 control list_controllers
```

Expected output:

```text
joint_state_broadcaster               active
joint_trajectory_controller_general   active
```

The robot trajectory action is available at:

```text
/joint_trajectory_controller_general/follow_joint_trajectory
```

## 4. staubli_moveit

This package implements motion planning, inverse kinematics and trajectory execution using MoveIt 2.

It integrates the robot description, Gazebo simulation and ROS 2 controllers, allowing movements to be planned from RViz2 or through Python scripts.

### Package creation

```bash
cd ~/staubli_ws/src

ros2 pkg create staubli_moveit \
  --build-type ament_cmake \
  --dependencies staubli_description staubli_control \
  moveit_configs_utils moveit_ros_move_group \
  moveit_kinematics moveit_planners_ompl \
  moveit_simple_controller_manager \
  moveit_py rclpy geometry_msgs
```

Create the required directories:

```bash
cd staubli_moveit
mkdir -p config launch rviz scripts
```

### Main files

| File | Description |
| --- | --- |
| `ik.yaml` | Configures the inverse kinematics solver. |
| `joint_limits.yaml` | Defines velocity and acceleration limits. |
| `moveit_py.yaml` | Configures the MoveIt Python API. |
| `moveit_vuelvitas.yaml` | Connects MoveIt with the trajectory controller. |
| `staubli_moveit.srdf` | Defines planning groups, named positions and collision exclusions. |
| `moveit.launch.py` | Launches Gazebo, ROS 2 Control, MoveIt and RViz2. |
| `moveit_py.launch.py` | Launches the Python motion planning script. |
| `moveit.rviz` | Contains the RViz visualization configuration. |
| `staubli_moveit_py.py` | Defines programmed robot movements. |

### MoveIt Configuration

- Planning group: `staubli`.
- Base link: `base_link`.
- Chain tip: `camera_link`.
- Inverse kinematics solver: KDL.
- Motion planning library: OMPL.
- Trajectory controller: `joint_trajectory_controller_general`.

### Execution with RViz2

Close previous standalone Gazebo instances before running the integrated launch:

```bash
ros2 launch staubli_moveit moveit.launch.py
```

This launch starts:

- Gazebo Harmonic.
- The Stäubli robot.
- ROS 2 Control.
- Joint trajectory controllers.
- MoveIt 2.
- RViz2.

To plan and execute a trajectory:

1. Start the simulation in Gazebo.
2. Set the RViz Fixed Frame to `base_link`.
3. Add the MotionPlanning display if necessary.
4. Select `staubli` as the planning group.
5. Define the Start State and Goal State.
6. Click Plan to generate the trajectory.
7. Click Execute to move the robot in Gazebo.

### Execution with Python

The robot can also execute programmed movements using MoveItPy.

First, launch the complete simulation:

```bash
ros2 launch staubli_moveit moveit.launch.py
```

Keep the simulation running and open another sourced terminal:

```bash
ros2 launch staubli_moveit moveit_py.launch.py
```

The robot executes the joint positions defined in:

```text
staubli_moveit/scripts/staubli_moveit_py.py
```

The desired joint configuration can be modified in the Python script:

```python
goal.set_joint_group_positions(
    'staubli',
    [1.715, -0.229, -1.568, -0.076, -1.394, 0.025]
)
```

The six values represent the desired angular positions of the robot joints in radians.

Additional joint configurations can be defined to create programmed movement sequences.

## RGB-D Camera

An RGB-D camera is integrated into the robot and configured in:

```text
staubli_gz/urdf/staubli_gz.urdf.xacro
```

### Camera specifications

| Parameter | Value |
| --- | --- |
| Sensor type | RGB-D |
| Resolution | 320 x 240 pixels |
| Update rate | 20 Hz |
| Horizontal field of view | Approximately 60° |
| Reference frame | camera_link |

### Camera topics

The following camera topics are configured in the ROS 2 Gazebo Bridge:

```text
/rgbd/image
/rgbd/depth_image
/rgbd/camera_info
/rgbd/points
```

### Camera visualization

To visualize the camera in Gazebo:

1. Start the simulation.
2. Open the Gazebo plugin menu.
3. Select Image Display.
4. Select the corresponding camera image topic.

The available camera topics can be verified using:

```bash
gz topic -l | grep rgbd
```

To visualize the camera through ROS 2, when the bridge and image viewer are available:

```bash
ros2 run rqt_image_view rqt_image_view
```

Select the `/rgbd/image` topic.

## Launch Commands Summary

| Package | Launch command |
| --- | --- |
| Robot description | `ros2 launch staubli_description display.launch.py` |
| Gazebo simulation | `ros2 launch staubli_gz staubli_gz.launch.py` |
| ROS 2 Control | `ros2 launch staubli_control staubli_vuelvas.launch.py` |
| MoveIt 2 | `ros2 launch staubli_moveit moveit.launch.py` |
| MoveIt Python API | `ros2 launch staubli_moveit moveit_py.launch.py` |

## Troubleshooting

### Package not found

Build and source the workspace again:

```bash
cd ~/staubli_ws
colcon build --symlink-install
source install/setup.bash
```

### Robot does not move in Gazebo

Make sure the simulation is running and both controllers are active:

```bash
ros2 control list_controllers
```

### Python executable not found

Check that the Python script has execution permissions:

```bash
cd ~/staubli_ws/src/staubli_tx60L_ros2/staubli_moveit
chmod +x scripts/staubli_moveit_py.py
```

Build the package again and source the workspace.

### Camera image not available

Make sure the simulation is running and verify the available camera topics:

```bash
gz topic -l | grep rgbd
ros2 topic list | grep rgbd
```

## Future Work

- Cartesian trajectory planning.
- RGB-D image processing.
- Object detection and localization.
- Point cloud processing.
- Automatic pick-and-place applications.
- Self-collision matrix validation.
- Integration with the physical robotic manipulator.

## References

- [ROS 2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)
- [Gazebo Harmonic Documentation](https://gazebosim.org/docs/harmonic/)
- [ROS 2 Control Documentation](https://control.ros.org/jazzy/index.html)
- [MoveIt 2 Documentation](https://moveit.picknik.ai/)
- [ROS Applications - MoveIt Own Robot](https://github.com/gdiaz-guevara/ros_applications/wiki/moveit_own_robot)
- [Stäubli Robotics](https://www.staubli.com/)

## Contributors

Academic robotics project developed at Pontificia Universidad Javeriana.

- santiagoLopez996
- Tatin17
- juanespiratova16

## License

This repository includes the Apache License 2.0.

See the [LICENSE](LICENSE) file for more information.

Third-party resources remain subject to their respective licenses.