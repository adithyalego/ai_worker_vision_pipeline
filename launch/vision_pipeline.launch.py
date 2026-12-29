from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    config_file = os.path.join(
        get_package_share_directory('ai_worker_vision_pipeline'),
        'config',
        'camera_params.yaml',
    )

    return LaunchDescription([
        Node(
            package='ai_worker_vision_pipeline',
            executable='detector_node',
            name='ai_worker_detector',
            output='screen',
            parameters=[config_file],
        ),
    ])
