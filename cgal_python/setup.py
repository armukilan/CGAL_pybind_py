
# Previous working verion

# import subprocess
# import os

# def build():
#     os.makedirs("build", exist_ok=True)
#     subprocess.run([
#         "cmake", "..",
#         "-DCMAKE_BUILD_TYPE=Release",
#         "-DCMAKE_TOOLCHAIN_FILE=C:/Users/mukil/dev/vcpkg/scripts/buildsystems/vcpkg.cmake",
#         "-DCGAL_DIR=C:/Users/mukil/dev/vcpkg/installed/x64-windows/share/cgal"
#     ], cwd="build", check=True)
#     subprocess.run([
#         "cmake", "--build", ".",
#         "--config", "Release"
#     ], cwd="build", check=True)

# if __name__ == "__main__":
#     build()

import subprocess
import os
import sys

def build():
    # Delete old build to avoid cache issues
    os.makedirs("build", exist_ok=True)
    
    python_executable = sys.executable  # Uses the exact Python running this script
    
    subprocess.run([
        "cmake", "..",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DCMAKE_TOOLCHAIN_FILE=C:/Users/mukil/dev/vcpkg/scripts/buildsystems/vcpkg.cmake",
        "-DCGAL_DIR=C:/Users/mukil/dev/vcpkg/installed/x64-windows/share/cgal",
        f"-DPython_EXECUTABLE={python_executable}",
        "-DVCPKG_APPLOCAL_DEPS=OFF"
    ], cwd="build", check=True)
    subprocess.run([
        "cmake", "--build", ".",
        "--config", "Release"
    ], cwd="build", check=True)

if __name__ == "__main__":
    build()