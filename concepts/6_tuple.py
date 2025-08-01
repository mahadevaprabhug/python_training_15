"""
Tuples:
        - We have option to store multiple values like list of employee names etc
        - We can store DUPLICATE values
        - Automatically index number will be assigned to each values
"""
print("Tuple PART-1")
print("How to store multiple values like list of employee names etc")
print("-"*20)
# -----------------

my_tuple = (10, 12.6, "emp-1", ("python", "java"))
print(my_tuple)

print("#"*40, end="\n\n")
##############################

print("Tuple PART-2")
print("Indexes are similar to strings. All 4 things will work here as well")
print("-"*20)
# -----------------

my_tuple = (10, 12.6, "emp-1", ("python", "java"))
print("my_tuple", my_tuple, end="\n\n")

print("1st Value:", my_tuple[0])
print("2nd Value:", my_tuple[1])
print("3rd Value:", my_tuple[2])
print("4th Value:", my_tuple[3])

print("#"*40, end="\n\n")
##############################

print("Tuple PART-3")
print("Methods present inside 'tuple' class")
print("-"*20)
# -----------------

print(dir(my_tuple))
# OR
# print(dir(tuple))

print("#"*40, end="\n\n")
##############################

print("Tuple PART-4")
print("Trying count() and index() methods")
print("-"*20)
# -----------------

my_tuple = (10, 12.6, "emp-1","emp-1", "emp-1", "emp-1", ("python", "java"))
print("my_tuple", my_tuple, end="\n\n")

count_of_emp_1 = my_tuple.count("emp-1")
index_of_emp_1 = my_tuple.index("emp-1") # returns 1st occurance

print("count_of_emp_1", count_of_emp_1) # 4
print("index_of_emp_1", index_of_emp_1) # 2

print("#"*40, end="\n\n")
##############################

# -----------------
# >>> # Function and Method Defference
# -----------------
# >>> # Function: No need call using any-variable/object-reference
# >>> # Example:
# >>> print("Hello")
# Hello
# >>>
# >>> # Method: Need to call using any-variable/object-reference
# >>> # Example:
# >>> my_string = "WEL COME"
# >>> my_string.upper() # using reference we are calling upper() method
# 'WEL COME'
# >>>
##############################