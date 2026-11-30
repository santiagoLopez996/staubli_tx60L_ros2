#!/usr/bin/env python3
"""Plan and execute NAO arm motions with the MoveIt 2 Python API (moveit_py).

Start the simulation + MoveIt first:
    ros2 launch nao_moveit_config nao_moveit.launch.py
Then:
    ros2 launch nao_moveit_config nao_moveit_py.launch.py
"""
import time

import rclpy
from geometry_msgs.msg import Pose
from moveit.core.robot_state import RobotState
from moveit.planning import MoveItPy
from rclpy.logging import get_logger

log = get_logger('staubli_moveit_py')


def plan_and_execute(robot, arm, label):
    """Plan from the current state to the goal already set in `arm` and execute it."""
    log.info(f'Planning: {label}')
    result = arm.plan()
    if not result:
        log.error(f'  planning FAILED: {label}')
        return False
    log.info('  plan found, executing...')
    robot.execute(result.trajectory, controllers=[])
    return True


def main():
    rclpy.init()
    # MoveItPy reads all MoveIt parameters given by the launch file
    staubli = MoveItPy(node_name='staubli_moveit_py')
    arm = staubli.get_planning_component('staubli')
    robot_model = staubli.get_robot_model()
    log.info('MoveItPy ready')
    time.sleep(3.0)   # let the action clients connect to the trajectory controllers

    # 1) Go to a NAMED pose defined in the SRDF
    arm.set_start_state_to_current_state()
    arm.set_goal_state(configuration_name='home')
    plan_and_execute(staubli, arm, 'named pose "home"')
    time.sleep(1.0)

    # 2) Go to a JOINT goal (radians)
    goal = RobotState(robot_model)
    goal.set_joint_group_positions('staubli', [1.715, -0.229, -1.568, -0.076, -1.394, 0.025])
    arm.set_start_state_to_current_state()
    arm.set_goal_state(robot_state=goal)
    plan_and_execute(staubli, arm, 'joint goal')
    time.sleep(1.0)


    # 4) Back home
    arm.set_start_state_to_current_state()
    arm.set_goal_state(configuration_name='home')
    plan_and_execute(staubli, arm, 'named pose "home"')

    log.info('Done')
    staubli.shutdown()     # stop MoveItPy cleanly BEFORE rclpy (avoids a crash at exit)
    rclpy.shutdown()


if __name__ == '__main__':
    main()