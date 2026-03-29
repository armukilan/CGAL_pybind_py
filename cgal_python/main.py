import sys
import os

# ============================================================
# WHAT IS THIS FILE?
# This is the only file you interact with daily.
# It imports the compiled CGAL module and calls CGAL functions
# as if they were normal Python functions.
# You never need to touch any C++ file to use CGAL here.
# ============================================================

# ============================================================
# WHEN TO RUN THIS FILE?
# Every time you want to run your CGAL code:
#     python main.py
#
# If you changed any C++ file before running this,
# make sure to run python setup.py first to rebuild.
# ============================================================

# ============================================================
# HOW TO ADD A NEW FUNCTION CALL?
# Step 1: Write the function in original/your_file.cpp
# Step 2: Declare and expose it in cgal_wrapper.cpp
# Step 3: Add the .cpp file to CMakeLists.txt
# Step 4: Run python setup.py
# Step 5: Call the function here like any normal Python function
#         Example: result = cgal_python.your_function(args)
# ============================================================

# --------------------------------------------------------
# PATH SETUP
# Tells Python where to find the compiled .pyd module.
# The .pyd file is located in build/Release/ after setup.py
# is run. Without this line, Python cannot find cgal_python.
# DO NOT change this line.
# --------------------------------------------------------
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "build", "Release"))

# --------------------------------------------------------
# IMPORT THE CGAL MODULE
# This imports the compiled cgal_python.pyd module.
# If this fails, make sure you have run python setup.py first.
# --------------------------------------------------------
import cgal_python

# --------------------------------------------------------
# CALL CGAL FUNCTIONS
# Call your CGAL functions here just like normal Python.
# Values are passed from Python → wrapper → C++ → CGAL
# and the result comes back to Python automatically.
#
# FORMAT:
#   result = cgal_python.function_name(arg1, arg2, ...)
#
# Add more function calls below as you add more CGAL functions.
# --------------------------------------------------------

# Calls run_distance() from original/distance.cpp
# Passes two points p(0, 0) and q(3, 4)
# Returns the squared distance between them
result = cgal_python.run_distance(0, 0, 3, 4)

# Print the result
# Expected output: 25.0  (because 3² + 4² = 25)
print(result)

## Run:
# Remove-Item -Recurse -Force build
# python setup.py
# python main.py
