# CGAL - Computational Geometry Algorithms Library

## What is CGAL?

CGAL is an open-source C++ library that provides reliable and efficient algorithms and data structures for computational geometry. It is widely used in fields such as computer graphics, robotics, geographic information systems (GIS), medical imaging, and scientific research.

With CGAL, you can work with geometric objects like points, lines, polygons, meshes, and point clouds, and perform complex operations such as triangulations, convex hulls, boolean operations, surface reconstruction, and much more.

---

## A Short History

- **1996** — CGAL was founded as a research project by a consortium of eight European and Israeli research institutions, with the goal of making computational geometry algorithms openly available.
- **2003** — CGAL became an open-source project, making it freely available to the public.
- **2010** — The CGAL Project transitioned to a new model where development is led by GeometryFactory, with continued contributions from the research community.
- **2024** — CGAL 6.0 was released, introducing major improvements including header-only support.
- **2025** — CGAL 6.1 was released, the latest stable version, adding new features such as 3D Constrained Delaunay Triangulations and Isosurface extraction.

---

## Installation on Windows

### Prerequisites
Before installing CGAL, make sure you have the following installed:

- [Visual Studio 2022 or later](https://visualstudio.microsoft.com) — with **Desktop development with C++** workload
- [Git](https://git-scm.com)

---

### Step 1: Install vcpkg

Open PowerShell and run:
```bash
cd C:\
mkdir dev
cd dev
git clone https://github.com/microsoft/vcpkg
cd vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
```

---

### Step 2: Add Windows Security Exclusion

To prevent Windows from blocking the build tools:

1. Open **Windows Security → Virus & threat protection → Manage settings**
2. Scroll to **Exclusions → Add or remove exclusions**
3. Click **Add an exclusion → Folder**
4. Add: `C:\dev\vcpkg`

---

### Step 3: Install CGAL
```bash
.\vcpkg install cgal:x64-windows
```

> This will automatically download and install all CGAL dependencies including GMP, MPFR, and Boost. This may take 15–30 minutes.

---

### Step 4: Verify Installation

Check that the following file exists:
```
C:\dev\vcpkg\installed\x64-windows\share\cgal\CGALConfig.cmake
```

If it exists, CGAL is successfully installed on your system. ✅


## Setting Up Your First CGAL Project in Visual Studio

### One-Time Setup (Never repeat these again ✅)

#### 1. Install Visual Studio 2022 or later
- Download **Visual Studio Community** (free) from [visualstudio.microsoft.com](https://visualstudio.microsoft.com)
- During install, check **"Desktop development with C++"**

#### 2. Install vcpkg
Open PowerShell and run:
```bash
cd C:\
mkdir dev
cd dev
git clone https://github.com/microsoft/vcpkg
cd vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
```
> If you don't have git, download it from [git-scm.com](https://git-scm.com) first

#### 3. Add vcpkg to Windows Security Exclusions
- Open **Windows Security → Virus & threat protection → Manage settings**
- Scroll to **Exclusions → Add or remove exclusions**
- Add folder: `C:\Users\<your-username>\dev\vcpkg`

#### 4. Install CGAL
```bash
.\vcpkg install cgal:x64-windows
```
> This takes 15–30 minutes. Do it once, never again.

---

### For Every New CGAL Project (Just a few steps 🚀)

#### 1. Create a new project in Visual Studio
- Open Visual Studio → **Create a new project**
- Search **CMake Project** → Click Next
- Give it a name → Click **Create**

#### 2. Edit `CMakePresets.json`
Add the toolchain line inside `"cacheVariables"` in the `windows-base` section:
```json
"cacheVariables": {
    "CMAKE_C_COMPILER": "cl.exe",
    "CMAKE_CXX_COMPILER": "cl.exe",
    "CMAKE_TOOLCHAIN_FILE": "C:/Users/<your-username>/dev/vcpkg/scripts/buildsystems/vcpkg.cmake"
}
```

#### 3. Replace the top-level `CMakeLists.txt`
```cmake
cmake_minimum_required(VERSION 3.10)

if (POLICY CMP0141)
  cmake_policy(SET CMP0141 NEW)
endif()

project(YourProjectName)

find_package(CGAL REQUIRED)

add_executable(YourProjectName YourProjectName/YourProjectName.cpp)
target_link_libraries(YourProjectName CGAL::CGAL)
```
> Replace `YourProjectName` with your actual project name each time

#### 4. Delete the inner `CMakeLists.txt`
Delete the `CMakeLists.txt` inside the subfolder — it is not needed.

#### 5. Write your code and run
Write your CGAL code in the `.cpp` file and hit the ▶ **Play button** in Visual Studio.

---

### Quick Reference

| Task | Repeat? |
|---|---|
| Install Visual Studio | ❌ Once |
| Install vcpkg | ❌ Once |
| Install CGAL via vcpkg | ❌ Once |
| Windows Security exclusion | ❌ Once |
| Edit `CMakePresets.json` | ✅ Every new project |
| Replace `CMakeLists.txt` | ✅ Every new project |

---

### Your First CGAL Program

Once the project is set up, replace the contents of your `.cpp` file with this:
```cpp
#include <iostream>
#include <CGAL/Simple_cartesian.h>

typedef CGAL::Simple_cartesian<double> Kernel;
typedef Kernel::Point_2 Point;

int main() {
    Point p(0, 0), q(3, 4);
    std::cout << "Distance: " << CGAL::squared_distance(p, q) << std::endl;
    return 0;
}
```

Hit ▶ **Play** and you should see:
```
Distance: 25
```

Congratulations! CGAL is working on your system. ✅


## Calling CGAL from Python using pybind11

### What is Python?
Python is a simple, beginner-friendly programming language widely used in data science, research, and automation.

---

### Why Python + CGAL?
CGAL is written in C++, which is powerful but complex to write. Python is much easier to read and write, but it is not fast enough for heavy geometric computations on its own. By combining both, we get the best of both worlds — **Python handles the simplicity and C++ handles the heavy computation**.

---

### What is pybind11?
[pybind11](https://pybind11.readthedocs.io/en/stable/) is a lightweight C++ library that acts as a **bridge between Python and C++**. It lets you write C++ code and call it directly from Python as if it were a normal Python function. Without pybind11, Python has no way to talk to C++ code.

---

### What is CMake here?
CMake is the build tool that **compiles your C++ and pybind11 code together** into a `.pyd` file — a special Python module that Python can import and use just like any other library.

---

### What is a `.pyd` file?
A `.pyd` file is the compiled output of your C++ + pybind11 code. Once built, Python treats it like any normal module — you just do `import cgal_python` and use it.

---

### What is `setup.py` here?
`setup.py` is a Python script that **automates the entire build process** for you. Instead of running cmake commands manually every time, you just run `python setup.py` and it handles everything automatically.

---

### Tools Overview

| Tool | Purpose |
|---|---|
| **Python** | Write simple code to call CGAL functions |
| **CGAL** | Does the heavy geometric computation in C++ |
| **pybind11** | Bridge that connects Python and C++ |
| **CMake** | Compiles and builds the C++ + pybind11 code |
| **setup.py** | Automates the build process |
| **.pyd file** | The final compiled module Python imports |


## Project Structure, File Organization and How Everything Works Together

### Folder Structure
```
cgal_python/
├── original/
│   └── distance.cpp     ← Your pure CGAL C++ code (Add any original CGAL C++ code in this file or in this subdirectory)
├── cgal_wrapper.cpp     ← pybind11 bridge between C++ and Python
├── CMakeLists.txt       ← Build instructions for CMake
├── setup.py             ← Automates the build process
├── main.py              ← Your Python code, the only file you run
└── build/               ← Auto-generated when you run setup.py
    └── Release/
        └── cgal_python.cpXXX-win_amd64.pyd  ← Compiled module Python imports
```

---

### How Everything Works Together
```
main.py
   │
   │  imports
   ▼
cgal_python.pyd  (compiled module)
   │
   │  was built from
   ▼
cgal_wrapper.cpp  (pybind11 bridge)
   │
   │  calls functions from
   ▼
original/distance.cpp  (your pure CGAL code)
   │
   │  uses
   ▼
CGAL Library  (installed via vcpkg)
```

---

### File by File Explanation

---

#### 1. `original/distance.cpp`
This is your **pure CGAL C++ code**. It contains the actual geometric computation logic. This file never imports pybind11 or knows anything about Python. It is pure C++ and pure CGAL. The only rule is that instead of `main()`, functions must have a name so the wrapper can call them. Also, make sure that all your pure CGAL code is inside this cpp file or inside this subdirectory. It makes the code clean and organized.

**What it does:**
- Defines CGAL types like `Kernel`, `Point_2`
- Contains functions that do the actual geometric computation
- Returns values back to whoever calls it

**Example:**
```cpp
// original/distance.cpp

#include <iostream>
#include <CGAL/Simple_cartesian.h>

typedef CGAL::Simple_cartesian<double> Kernel;
typedef Kernel::Point_2 Point;

// Accepts coordinates from Python via the wrapper
// Returns the computed result back to the wrapper
double run_distance(double x1, double y1, double x2, double y2) {
    Point p(x1, y1), q(x2, y2);
    return CGAL::to_double(CGAL::squared_distance(p, q));
}
```

---

#### 2. `cgal_wrapper.cpp`
This is the **pybind11 bridge**. It sits between your C++ code and Python. It does not contain any CGAL logic — it just declares the functions from `distance.cpp` (or any other cpp file) and exposes them to Python using pybind11.

**What it does:**
- Declares functions from `distance.cpp` so it can call them
- Uses `PYBIND11_MODULE` to create a Python module
- Uses `m.def()` to expose each function to Python
- Defines what arguments each function takes from Python

**Example:**
```cpp
// cgal_wrapper.cpp

#include <pybind11/pybind11.h>

// Declare the function from distance.cpp
// This tells the wrapper that this function exists somewhere
double run_distance(double x1, double y1, double x2, double y2);

namespace py = pybind11;

// This creates the Python module called "cgal_python"
// When Python does "import cgal_python", this is what it loads
PYBIND11_MODULE(cgal_python, m) {

    // Expose run_distance to Python
    // Python will call it as cgal_python.run_distance(x1, y1, x2, y2)
    m.def("run_distance", &run_distance,
          py::arg("x1"), py::arg("y1"),
          py::arg("x2"), py::arg("y2"));
}
```

---

#### 3. `CMakeLists.txt`
This is the **build instruction file**. CMake reads this file and figures out how to compile everything into a `.pyd` file. It is a plain text file with its own syntax — not C++ and not Python.

**What it does:**
- Sets up the project name
- Points to vcpkg so it can find CGAL
- Points to your Python installation
- Tells CMake which `.cpp` files to compile together
- Links CGAL and Python libraries into the final `.pyd`

**Full file with explanation of every line:**
```cmake
# Minimum version of CMake required
cmake_minimum_required(VERSION 3.15)

# Name of the project
project(cgal_python)

# Tell CMake where vcpkg is so it can find CGAL and pybind11
set(CMAKE_TOOLCHAIN_FILE "C:/Users/<your-username>/dev/vcpkg/scripts/buildsystems/vcpkg.cmake")

# Tell CMake where YOUR Python is installed
# This prevents CMake from picking up the wrong Python version
set(Python_EXECUTABLE "C:/Users/<your-username>/AppData/Local/Programs/Python/Python314/python.exe")
set(Python_INCLUDE_DIR "C:/Users/<your-username>/AppData/Local/Programs/Python/Python314/include")
set(Python_LIBRARY "C:/Users/<your-username>/AppData/Local/Programs/Python/Python314/libs/python314.lib")

# Find and load the CGAL library
find_package(CGAL REQUIRED)

# Find and load the pybind11 library
find_package(pybind11 CONFIG REQUIRED)

# Compile BOTH cpp files together into one Python module called cgal_python
# If you add more .cpp files in future, add them here
pybind11_add_module(cgal_python cgal_wrapper.cpp original/distance.cpp)

# Link CGAL into the compiled module
target_link_libraries(cgal_python PRIVATE CGAL::CGAL)

# Link Python headers and library into the compiled module
target_include_directories(cgal_python PRIVATE
    "C:/Users/<your-username>/AppData/Local/Programs/Python/Python314/include"
)
target_link_libraries(cgal_python PRIVATE
    "C:/Users/<your-username>/AppData/Local/Programs/Python/Python314/libs/python314.lib"
)
```

**What to change in `CMakeLists.txt` when adding new files:**

Every time you add a new `.cpp` file in `original/`, you must add it to this line:
```cmake
# Before - only one file
pybind11_add_module(cgal_python cgal_wrapper.cpp original/distance.cpp)

# After - added a new file called convex_hull.cpp
pybind11_add_module(cgal_python cgal_wrapper.cpp original/distance.cpp original/convex_hull.cpp)
```

That is the **only line you need to change** in `CMakeLists.txt` when adding new CGAL files.

---

#### 4. `setup.py`
This is the **automation script**. Instead of running cmake commands manually in the terminal every time, you just run `python setup.py` and it does everything for you automatically.

**What it does:**
- Creates the `build/` folder
- Runs `cmake` to configure the project
- Runs `cmake --build` to compile everything
- Produces the final `.pyd` file in `build/Release/`

**Example:**
```python
# setup.py

import subprocess
import os
import sys

def build():
    # Create build folder if it does not exist
    os.makedirs("build", exist_ok=True)

    # Step 1: Configure - tell CMake where everything is
    subprocess.run([
        "cmake", "..",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DCMAKE_TOOLCHAIN_FILE=C:/Users/<your-username>/dev/vcpkg/scripts/buildsystems/vcpkg.cmake",
        "-DCGAL_DIR=C:/Users/<your-username>/dev/vcpkg/installed/x64-windows/share/cgal",
        f"-DPython_EXECUTABLE={sys.executable}",
        "-DVCPKG_APPLOCAL_DEPS=OFF"
    ], cwd="build", check=True)

    # Step 2: Build - compile everything into the .pyd file
    subprocess.run([
        "cmake", "--build", ".",
        "--config", "Release"
    ], cwd="build", check=True)

if __name__ == "__main__":
    build()
```

**When to run `setup.py`:**

| Situation | Run setup.py? |
|---|---|
| First time setup | ✅ Yes |
| Added a new `.cpp` file | ✅ Yes |
| Changed `cgal_wrapper.cpp` | ✅ Yes |
| Changed `distance.cpp` | ✅ Yes |
| Changed only `main.py` | ❌ No, just run `python main.py` |

---

#### 5. `main.py`
This is the **only file you interact with daily**. It imports the compiled module and calls your CGAL functions as if they were normal Python functions.

**What it does:**
- Tells Python where to find the compiled `.pyd` module
- Imports the module
- Calls CGAL functions with Python values
- Prints or uses the results

**Example:**
```python
# main.py

import sys
import os

# Tell Python where the compiled .pyd module is located
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "build", "Release"))

# Import the compiled CGAL Python module
import cgal_python

# Call the CGAL function just like a normal Python function
# Values are passed from Python → wrapper → distance.cpp → CGAL
result = cgal_python.run_distance(0, 0, 3, 4)

# Print the result
print(result)  # Output: 25.0
```

---

### Complete Data Flow

Here is exactly what happens when you run `python main.py`:
```
1. main.py calls cgal_python.run_distance(0, 0, 3, 4)
        │
        ▼
2. pybind11 receives the call in cgal_wrapper.cpp
   and forwards it to run_distance() in distance.cpp
        │
        ▼
3. distance.cpp creates CGAL Point objects
   Point p(0, 0), q(3, 4)
   and calls CGAL::squared_distance(p, q)
        │
        ▼
4. CGAL computes the result → 25.0
        │
        ▼
5. Result travels back through wrapper → pybind11 → Python
        │
        ▼
6. main.py prints 25.0
```

---

### Summary Table

| File | Language | Touch daily? | Purpose |
|---|---|---|---|
| `original/distance.cpp` | C++ | ❌ Rarely | Pure CGAL computation logic |
| `cgal_wrapper.cpp` | C++ | ❌ Rarely | Bridge between C++ and Python |
| `CMakeLists.txt` | CMake | ❌ Only when adding files | Build instructions |
| `setup.py` | Python | ❌ Only after changes to C++ | Automates the build |
| `main.py` | Python | ✅ Always | Your daily Python code |

## How to Execute the Code Each Time You Make a Change

### Rule of Thumb
> If you changed any **C++ file** → run `python setup.py` first, then `python main.py`
> If you changed only **`main.py`** → just run `python main.py` directly

---

### Case 1: Running for the Very First Time
```bash
cd C:\Users\<your-username>\dev\cgal_python
python setup.py
python main.py
```

---

### Case 2: You changed `main.py` only
```bash
python main.py
```
> No rebuild needed. Python files do not need compilation.

---

### Case 3: You changed `distance.cpp`
```bash
python setup.py
python main.py
```

---

### Case 4: You added a new `.cpp` file in `original/`
1. Add the new file to `CMakeLists.txt`:
```cmake
pybind11_add_module(cgal_python cgal_wrapper.cpp original/distance.cpp original/your_new_file.cpp)
```
2. Expose the new function in `cgal_wrapper.cpp`
3. Then run:
```bash
python setup.py
python main.py
```

---

### Case 5: You changed `cgal_wrapper.cpp`
```bash
python setup.py
python main.py
```

---

### Case 6: Something is broken and nothing works
Do a clean rebuild — delete the build folder and start fresh:
```bash
Remove-Item -Recurse -Force build
python setup.py
python main.py
```

---

### Quick Reference Table

| What you changed | Run setup.py? | Run main.py? |
|---|---|---|
| First time | ✅ Yes | ✅ Yes |
| `main.py` only | ❌ No | ✅ Yes |
| `distance.cpp` | ✅ Yes | ✅ Yes |
| `cgal_wrapper.cpp` | ✅ Yes | ✅ Yes |
| Added new `.cpp` file | ✅ Yes | ✅ Yes |
| `CMakeLists.txt` | ✅ Yes | ✅ Yes |
| Nothing works / errors | 🔄 Clean rebuild | ✅ Yes |