"""
Functions with variable arguments
1. Functions with variable POSITIONAL arguments
2. Functions with variable KEYWORD arguments
"""
print("1. Functions with variable POSITIONAL arguments")
print("-"*20)
# -----------------

def add(*a):
    print("Received all values and keeping all values in TUPLE:", a)

add()
add(10)
add(10, 20, 30, 40, 50)

print("#"*40, end="\n\n")
##############################

print("2. Functions with variable KEYWORD arguments")
print("-"*20)
# -----------------

def employee_profile(**a):
    print("Received all argument-name-and-values and keeping all in DICTIONARY:", a)

employee_profile()
employee_profile(name="emp-1", company="comp-1")
employee_profile(name="emp-2", company="comp-2", email="emp-2@xyzabc.com")

print("#"*40, end="\n\n")
##############################
