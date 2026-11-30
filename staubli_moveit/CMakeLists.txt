cmake_minimum_required(VERSION 3.8)
project(staubli_moveit)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config launch rviz DESTINATION share/${PROJECT_NAME}/)
# install(PROGRAMS scripts/staubli_moveit_py.py DESTINATION lib/${PROJECT_NAME})

ament_package()