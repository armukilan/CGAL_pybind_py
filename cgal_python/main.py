import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "build", "Release"))

import cgal_python

result = cgal_python.run_distance(0, 0, 3, 4)
print(result)  # Output: 25.0

## Run:
# Remove-Item -Recurse -Force build
# python setup.py
# python main.py
