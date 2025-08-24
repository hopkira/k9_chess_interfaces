cmake_minimum_required(VERSION 3.8)
project(k9_chess_interfaces)

# Default to C++17
if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# Generate messages
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/GameEvent.msg"
  "msg/BoardState.msg"
  "srv/SendMove.srv"
  "srv/StartGame.srv"
  "srv/StopGame.srv"
  "srv/GetState.srv"
  "action/ComputeMove.action"
)

# Export dependencies
ament_export_dependencies(rosidl_default_runtime)

# Mark package for ament_cmake
ament_package()

