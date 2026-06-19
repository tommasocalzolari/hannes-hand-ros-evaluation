cmake_minimum_required(VERSION 3.0.2)
project(hannes_control)

find_package(catkin REQUIRED COMPONENTS
  rospy
  std_msgs
)

catkin_package()

catkin_install_python(PROGRAMS
  scripts/hannes_client.py
  scripts/data_logger.py
  scripts/tracking_client.py
  scripts/mock_publisher.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
