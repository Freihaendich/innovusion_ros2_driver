cmake_minimum_required(VERSION 3.5)
project(launch_railaixs_driver)

# ROS2- und CMake-Spezifikationen
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

# Installationsregeln für Konfigurations- und Launch-Dateien
install(DIRECTORY config/
  DESTINATION share/${PROJECT_NAME}/config
)

install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}/launch
)

install(DIRECTORY resource/
  DESTINATION share/${PROJECT_NAME}/resource
)

# Setup für die ament_cmake-Pakete
ament_package()