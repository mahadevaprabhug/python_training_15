"""
In this program, we are accessing
- Variables
- Functions
- CLasses
present in mymodule library
"""

print("1-WAY: Using 'import-statement'")
print("-"*20)
# -----------------

import mymodule

print("Course:", mymodule.course)

add_result = mymodule.add(10, 20)
print("add_result:", add_result)

e1 = mymodule.MyClass()
e1.add_name("emp-1")
print("Name:", e1.get_name())

print("#"*40, end="\n\n")
##############################

print("2-WAY: Using 'from-import-statement'")
print("-"*20)
# -----------------

from mymodule import course, add, MyClass

print("Course:", course)

add_result = add(10, 20)
print("add_result:", add_result)

e1 = MyClass()
e1.add_name("emp-1")
print("Name:", e1.get_name())

print("#"*40, end="\n\n")
##############################


print("WITH SHORTCUT: 1-WAY: Using 'import-statement'")
print("-"*20)
# -----------------

import mymodule as mm

print("Course:", mm.course)

add_result = mm.add(10, 20)
print("add_result:", add_result)

e1 = mm.MyClass()
e1.add_name("emp-1")
print("Name:", e1.get_name())

print("#"*40, end="\n\n")
##############################

print("WITH SHORTCUT: 2-WAY: Using 'from-import-statement'")
print("-"*20)
# -----------------

from mymodule import course as c, add as a, MyClass as MC

print("Course:", c)

add_result = a(10, 20)
print("add_result:", add_result)

e1 = MC()
e1.add_name("emp-1")
print("Name:", e1.get_name())

print("#"*40, end="\n\n")
##############################
