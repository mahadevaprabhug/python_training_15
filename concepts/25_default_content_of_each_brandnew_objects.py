"""
Default content present in each brand-new cubicles or objects
"""

print("Creating own class:")
print("-"*20)
# -----------------

class Employee:
    pass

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
# Total Cubicles/Objects: 3
# -----------------
# 1) Employee 2) e1 3) e2
##############################

print("DATA present in each brand new cubicle/objects")
print("-"*20)
# -----------------

print("DATA present in each brand new cubicle/object 'Employee':", Employee)
print("DATA present in each brand new cubicle/object 'e1':", e1)
print("DATA present in each brand new cubicle/object 'e2':", e2)

print("#"*40, end="\n\n")
##############################

print("METHODS present in each brand new cubicle/objects")
print("-"*20)
# -----------------

print("METHODS present in each brand new cubicle/object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present in each brand new cubicle/object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present in each brand new cubicle/object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
##############################
