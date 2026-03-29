import subprocess
import os
import sys

# ============================================================
# WHAT IS THIS FILE?
# This is the build automation script.
# Instead of running cmake commands manually in the terminal
# every time you make a change to a C++ file, you just run:
#     python setup.py
# and it handles everything automatically.
# It produces a compiled .pyd file in build/Release/ which
# Python imports as a normal module.
# ============================================================

# ============================================================
# WHEN TO RUN THIS FILE?
# - First time setup
# - After changing distance.cpp or any C++ file in original/
# - After changing cgal_wrapper.cpp
# - After adding a new .cpp file and updating CMakeLists.txt
# - After changing CMakeLists.txt
#
# DO NOT need to run this if you only changed main.py
# In that case, just run: python main.py directly
# ============================================================

# ============================================================
# IF SOMETHING IS BROKEN
# Delete the build folder and run this script again:
#     Remove-Item -Recurse -Force build
#     python setup.py
# ============================================================

def build():

    # --------------------------------------------------------
    # CREATE BUILD FOLDER
    # Creates the build/ folder if it does not already exist.
    # This is where all compiled files will be placed.
    # --------------------------------------------------------
    os.makedirs("build", exist_ok=True)

    # --------------------------------------------------------
    # STEP 1: CMAKE CONFIGURE
    # This step reads CMakeLists.txt and prepares the build.
    # It tells CMake:
    #   - BUILD TYPE    : Release (optimized, not debug)
    #   - TOOLCHAIN     : where vcpkg is so it can find CGAL
    #   - CGAL_DIR      : exact location of CGALConfig.cmake
    #   - Python        : which Python to use (your Python 3.14)
    #   - APPLOCAL_DEPS : OFF so vcpkg does not override Python
    # --------------------------------------------------------
    subprocess.run([
        "cmake", "..",

        # Build in Release mode (optimized)
        "-DCMAKE_BUILD_TYPE=Release",

        # Tell CMake where vcpkg is so it can find CGAL and pybind11
        # CHANGE THIS if your vcpkg is installed in a different location
        "-DCMAKE_TOOLCHAIN_FILE=C:/Users/<your-username>/dev/vcpkg/scripts/buildsystems/vcpkg.cmake",

        # Tell CMake the exact location of CGALConfig.cmake
        # CHANGE THIS if your vcpkg is installed in a different location
        "-DCGAL_DIR=C:/Users/<your-username>/dev/vcpkg/installed/x64-windows/share/cgal",

        # Tell CMake to use YOUR Python, not vcpkg's Python
        # sys.executable automatically picks the Python running this script
        # DO NOT hardcode this — sys.executable always points to the right one
        f"-DPython_EXECUTABLE={sys.executable}",

        # Prevent vcpkg from overriding your Python with its own version
        "-DVCPKG_APPLOCAL_DEPS=OFF"

    ], cwd="build", check=True)

    # --------------------------------------------------------
    # STEP 2: CMAKE BUILD
    # This step compiles all the C++ files and produces
    # the final .pyd file in build/Release/
    # The .pyd file is what Python imports as "cgal_python"
    # --------------------------------------------------------
    subprocess.run([
        "cmake", "--build", ".",
        "--config", "Release"
    ], cwd="build", check=True)


# ============================================================
# ENTRY POINT
# This ensures build() only runs when you execute this file
# directly with: python setup.py
# ============================================================
if __name__ == "__main__":
    build()