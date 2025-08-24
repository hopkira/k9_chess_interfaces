from setuptools import setup

package_name = 'k9_chess_interfaces'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    py_modules=[],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Richard Hopkins',
    maintainer_email='hopkira@gmail.com',
    description='ROS 2 interfaces (msgs, srvs, actions) for K9 Chess Robot',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={},
)
