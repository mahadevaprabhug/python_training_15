"""
How to store values in each cubicle or object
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

print("Store Values In Each Cubicle/Object")
print("-"*20)
# -----------------

Employee.company = "XYZ Company"
# inside cubicle/object 'Employee', it will create one variable 'company' and store values "XYZ company"
Employee.head_office = "Head Office Location"
# inside cubicle/object 'Employee', it will create one more variable 'head_office' and store values "Head Office Location"

e1.name = "emp-1"
e1.email = "emp-1@xyzcompany.com"

e2.name = "emp-2"
e2.email = "emp-2@xyzcompany.com"
e2.phone = "123-456-7890"

print("#"*40, end="\n\n")
##############################

print("DATA present Inside Each Cubicle/Object")
print("-"*20)
# -----------------

print("company name:", Employee.company)
print("head office:", Employee.head_office, end="\n\n")

print("Employee 1 Name:", e1.name)
print("Employee 1 Email:", e1.email, end="\n\n")

print("Employee 2 Name:", e2.name)
print("Employee 2 Email:", e2.email)
print("Employee 2 Phone:", e2.phone, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("METHODS/VARIABLE present in each brand new cubicle/objects")
print("-"*20)
# -----------------

print("METHODS present in each brand new cubicle/object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present in each brand new cubicle/object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present in each brand new cubicle/object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
##############################
