"""
2 things
1. List of directories where import will look for mudules/packages
2. How to add new location to 'import'. So that 'import' will look in that location as well
"""

print("1. List of directories where import will look for mudules/packages")
print("-"*20)
# -----------------

import sys
print(sys.path) # 'import' will refer this, and search in list of directories

print("#"*40, end="\n\n")
##############################

print("2. How to add new location to 'import'. So that 'import' will look in that location as well")
print("-"*20)
# -----------------

import sys
sys.path.append(r"D:\mylib1")
sys.path.append(r"D:\mylib2")
sys.path.append(r"D:\mylib3")
print(sys.path)

# NOTE: Before importing, 1st we need to add in sys.path

print("#"*40, end="\n\n")
##############################
