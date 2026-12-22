import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    ur_driver_launch = os.path.join(
        get_package_share_directory('ur_robot_driver'),
        'launch',
        'ur_control.launch.py'
    )

    ur_simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(ur_driver_launch),
        launch_arguments={
            'ur_type': 'ur5',
            'robot_ip': 'yyy.yyy.yyy.yyy',
            'use_mock_hardware': 'true',
            'launch_rviz': 'true',
            'initial_joint_controller': 'joint_trajectory_controller',
        }.items()
    )

    mock_camera_node = Node(
        package='robot_click_control',
        executable='mock_camera_node',
        name='mock_camera_node',
        output='screen'
    )

    click_control_node = Node(
        package='robot_click_control',
        executable='ur5_click_control_node',
        name='ur5_click_control_node',
        output='screen',
        remappings=[
            ('/scaled_joint_trajectory_controller/joint_trajectory',
             '/joint_trajectory_controller/joint_trajectory'),
        ],
    )

    return LaunchDescription([
        ur_simulation,
        mock_camera_node,
        click_control_node,
    ])