"""
for-loop: for iterating any collection, we can use for-loop
"""

print("for loop with strings")
print("-"*20)
# -----------------

my_string = "Python"
print("my_string: ", my_string, end="\n\n")

for i in my_string:
    print("Statement-1: Character is:", i)
    print("Statement-2: Character is:", i)
    print("Statement-3: Character is:", i)
    print("Statement-4: Character is:", i)


print("#"*40, end="\n\n")
##############################

print("for loop with list/tuple/any-collection")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3"]
print("my_list: ", my_list, end="\n\n")

for j in my_list:
    print("Statement-1: Employee Name is:", j)
    print("Statement-2: Employee Name is:", j)
    print("Statement-3: Employee Name is:", j)
    print("Statement-4: Employee Name is:", j)
    print("Statement-5: Employee Name is:", j)

print("#"*40, end="\n\n")
##############################

print("for loop with Dictionary")
print("-"*20)
# -----------------

my_dictionary = {"course": "python", "mode": "online"}
print("my_dictionary: ", my_dictionary, end="\n\n")

for k in my_dictionary: # Iterate key
    print("Key is:", k)
    print("Value is:", my_dictionary[k])

print("#"*40, end="\n\n")
##############################

print("'break-statement:', End for-loop in between")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5" ]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Please execute code till we get emp-3
for j in my_list:
    print("Statement-1: Employee Name is:", j)
    print("Statement-2: Employee Name is:", j)
    print("Statement-3: Employee Name is:", j)
    print("Statement-4: Employee Name is:", j)
    print("Statement-5: Employee Name is:", j)
    if j == "emp-3": # We are planning to end the loop
        break

print("#"*40, end="\n\n")
##############################

print("'continue-statement:', We can skip current iteration and go for next iteration")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-3", "emp-5" "emp-3", "emp-6",]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Please execute code except 'emp-3'
for j in my_list:
    if j == "emp-3":
        print("got value 'emp-3'")
        print("Skipping current iteration")
        print("Going for next iteration")
        continue

    print("Statement-1: Employee Name is:", j)
    print("Statement-2: Employee Name is:", j)
    print("Statement-3: Employee Name is:", j)
    print("Statement-4: Employee Name is:", j)
    print("Statement-5: Employee Name is:", j, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("WITHOUT using for-else block")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "XYZNew emp-1", "emp-4", "XYZNew emp-2", "emp-5", "emp-3", "emp-6"]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Check whether New employee names are present or not
# if found print "FOUND"
# else print "NOT FOUND"
# NOTE: if one employee found then no need to proceed for verifying other values

my_flag = 0
for j in my_list:
    if j.startswith("New emp"):
        print("New Employee Found")
        my_flag = 1
        break

if my_flag == 0:
    print("No new employee found")

print("#"*40, end="\n\n")
##############################

print("USING for-else block")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "XYZNew emp-1", "emp-4", "XYZNew emp-2", "emp-5", "emp-3", "emp-6"]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Check whether New employee names are present or not
# if found print "FOUND"
# else print "NOT FOUND"
# NOTE: if one employee found then no need to proceed for verifying other values

for j in my_list:
    if j.startswith("New emp"):
        print("New Employee Found")
        break
else:
    print("No new employee found")

# How 'for-else' works?
# Feature-1:  after completing for-loop, it will execute 'else-block'
# Feature-2:   'break' will not only comeout from  for-loop, it will also not execute else-block

print("#"*40, end="\n\n")
##############################
