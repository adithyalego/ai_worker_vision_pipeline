from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'ai_worker_vision_pipeline'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Adithya Nair',
    maintainer_email='adithya@example.com',
    description='Modular ROS 2 Jazzy perception pipeline for the ROBOTIS AI Worker.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'detector_node = ai_worker_vision.detector_node:main',
        ],
    },
)
