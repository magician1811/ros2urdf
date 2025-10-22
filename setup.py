from setuptools import setup

package_name = 'simple_urdf_robot'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='magician1811',
    maintainer_email='themagician1811@gmail.com',
    description='Simple URDF Robot Publisher in ROS2',
    license='MIT',
    entry_points={
        'console_scripts': [
            'robot_pub = simple_urdf_robot.robot_publisher:main',
        ],
    },
)
