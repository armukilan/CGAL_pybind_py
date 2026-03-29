cmake_minimum_required(VERSION 3.15)
project(cgal_python)

set(CMAKE_TOOLCHAIN_FILE "C:/Users/mukil/dev/vcpkg/scripts/buildsystems/vcpkg.cmake")

find_package(CGAL REQUIRED)

set(Python_EXECUTABLE "C:/Users/mukil/AppData/Local/Programs/Python/Python314/python.exe")
set(Python_INCLUDE_DIR "C:/Users/mukil/AppData/Local/Programs/Python/Python314/include")
set(Python_LIBRARY "C:/Users/mukil/AppData/Local/Programs/Python/Python314/libs/python314.lib")

find_package(pybind11 CONFIG REQUIRED)

# Include BOTH files here
pybind11_add_module(cgal_python cgal_wrapper.cpp original/distance.cpp)
target_link_libraries(cgal_python PRIVATE CGAL::CGAL)

target_include_directories(cgal_python PRIVATE
    "C:/Users/mukil/AppData/Local/Programs/Python/Python314/include"
)
target_link_libraries(cgal_python PRIVATE
    "C:/Users/mukil/AppData/Local/Programs/Python/Python314/libs/python314.lib"
)