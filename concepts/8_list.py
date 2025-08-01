"""
lists:
        - We have option to store multiple values like list of employee names etc
        - We can store DUPLICATE values
        - Automatically index number will be assigned to each values
"""
print("list PART-1")
print("How to store multiple values like list of employee names etc")
print("-"*20)
# -----------------

my_list = [10, 12.6, "emp-1", ("python", "java")]
print(my_list)

print("#"*40, end="\n\n")
##############################

print("list PART-2")
print("Indexes are similar to strings. All 4 things will work here as well")
print("-"*20)
# -----------------

my_list = [10, 12.6, "emp-1", ("python", "java")]
print("my_list", my_list, end="\n\n")

print("1st Value:", my_list[0])
print("2nd Value:", my_list[1])
print("3rd Value:", my_list[2])
print("4th Value:", my_list[3])

print("#"*40, end="\n\n")
##############################

print("list PART-3")
print("Methods present inside 'list' class")
print("-"*20)
# -----------------

print(dir(my_list))
# OR
# print(dir(list))

print("#"*40, end="\n\n")
##############################

print("list PART-4")
print("Trying count() and index() methods")
print("-"*20)
# -----------------

my_list = [10, 12.6, "emp-1","emp-1", "emp-1", "emp-1", ("python", "java")]
print("my_list", my_list, end="\n\n")

count_of_emp_1 = my_list.count("emp-1")
index_of_emp_1 = my_list.index("emp-1") # returns 1st occurance

print("count_of_emp_1", count_of_emp_1) # 4
print("index_of_emp_1", index_of_emp_1) # 2

print("#"*40, end="\n\n")
##############################

print("list PART-5")
print("ADD/UPDATE/REMOVE")
print("-"*20)
# -----------------

my_list = [10, 12.6, "emp-1","emp-1", "emp-1", "emp-1", ("python", "java")]
print("my_list", my_list, end="\n\n")

# ADD
my_list.insert(2, "new employee-1")
print("my_list after inserting new employee-1 to 2nd position", my_list, end="\n\n")
# [10, 12.6, 'new employee-1', 'emp-1', 'emp-1', 'emp-1', 'emp-1', ('python', 'java')]

# UPDATE
my_list[3] = "new employee-2"
print("my_list after updating 4th value", my_list, end="\n\n")
# [10, 12.6, 'new employee-1', 'new employee-2', 'emp-1', 'emp-1', 'emp-1', ('python', 'java')]

# Remove last value
my_list.pop() # last value
# [10, 12.6, 'new employee-1', 'new employee-2', 'emp-1', 'emp-1', 'emp-1']
my_list.pop(4) # Value at index-4
# [10, 12.6, 'new employee-1', 'new employee-2', 'emp-1', 'emp-1']
print("my_list after Removing some values", my_list, end="\n\n")

print("#"*40, end="\n\n")
##############################

