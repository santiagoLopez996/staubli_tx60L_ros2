"""Run scripts/nao_moveit_py.py with all the MoveIt parameters it needs.
(nao_moveit.launch.py must be running.)"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    staubli_urdf = os.path.join(get_package_share_directory('staubli_control'),
                            'urdf', 'staubli_control.urdf.xacro')
    moveit_config = (
        MoveItConfigsBuilder('staubli', package_name='staubli_moveit')
        .robot_description(file_path=staubli_urdf)
        .robot_description_semantic(file_path='config/staubli_moveit.srdf')
        .robot_description_kinematics(file_path='config/ik.yaml')
        .joint_limits(file_path='config/joint_limits.yaml')
        .trajectory_execution(file_path='config/moveit_vuelvitas.yaml')
        .planning_pipelines(pipelines=['ompl'])
        .moveit_cpp(file_path='config/moveit_py.yaml')   # extra params for moveit_py
        .to_moveit_configs()
    )
    return LaunchDescription([
        Node(package='staubli_moveit', executable='staubli_moveit_py.py', output='screen',
             parameters=[moveit_config.to_dict(), {'use_sim_time': True}]),
    ])