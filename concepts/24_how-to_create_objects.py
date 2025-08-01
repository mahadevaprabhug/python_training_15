"""
How to create objects?
- Answer: Using class we can create n number of cubicles/objects in the memory

In this section, 2 terms
1. CLASS object
2. INSTANCE objects
"""

print("Creating own class: 1-way")
print("-"*20)
# -----------------

class Employee:
    pass

# about 'pass':
# - pass is dummy keyword
# Use 'pass' to keep any block empty like if-block, for-block etc

# About 'Employee' class
# - 'Employee' class is empty class
# - 'Employee' class is valid class even though it is empty class
# - Valid class means,
#       -- using this empty class we can create object
#       -- inside each object, we can store the data
#       -- Since, it is empty class, 0 functionalities
#           So, we can use empty class object to ONLY store the data
#           and access the data

# 1st & 2nd way: Both the way of defining the classes are same
print("#"*40, end="\n\n")
##############################

print("Creating own class: 2-way")
print("-"*20)
# -----------------

class Employee(object):
    pass

# 1st & 2nd way: Both the way of defining the classes are same
print("#"*40, end="\n\n")
##############################

print("Creating 2 objects")
print("-"*20)
# -----------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
##############################

# -----------------
# Total number of objects/cubicles present in memory
# -----------------
# Total 3 cubicles/objects are present
# CLASS OBJECT: by default, in the name class, it will create one cubicle/object in the memory
#               to keep common data
# INSTANCE OBJECTS: Which we are creating. Here it is e1 & e2
##############################

