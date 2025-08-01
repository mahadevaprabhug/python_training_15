"""
while-loop: We can provide some condition and till that condition is true,
we can execute the loop.
"""

print("while-example")
print("-"*20)
# -----------------

x = 0
while x < 5:
    print("Statement-1: Value of x is:", x)
    print("Statement-2: Value of x is:", x)
    print("Statement-3: Value of x is:", x)
    print("Statement-4: Value of x is:", x)
    print("Statement-5: Value of x is:", x, end="\n\n")
    x = x + 1

print("#"*40, end="\n\n")
##############################

print("'break-statement:', End while-loop in between")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5" ]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Please execute code till we get emp-3
index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
    print("Statement-1: Employee Name is:", j)
    print("Statement-2: Employee Name is:", j)
    print("Statement-3: Employee Name is:", j)
    print("Statement-4: Employee Name is:", j)
    print("Statement-5: Employee Name is:", j)
    if j == "emp-3": # We are planning to end the loop
        break


# # REQUIREMENT: Please execute code till we get emp-3
# for j in my_list:
#     print("Statement-1: Employee Name is:", j)
#     print("Statement-2: Employee Name is:", j)
#     print("Statement-3: Employee Name is:", j)
#     print("Statement-4: Employee Name is:", j)
#     print("Statement-5: Employee Name is:", j)
#     if j == "emp-3": # We are planning to end the loop
#         break

print("#"*40, end="\n\n")
##############################

print("'continue-statement:', We can skip current iteration and go for next iteration")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-3", "emp-5" "emp-3", "emp-6",]
print("my_list: ", my_list, end="\n\n")


# REQUIREMENT: Please execute code except 'emp-3'
index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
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

# # REQUIREMENT: Please execute code except 'emp-3'
# for j in my_list:
#     if j == "emp-3":
#         print("got value 'emp-3'")
#         print("Skipping current iteration")
#         print("Going for next iteration")
#         continue
#
#     print("Statement-1: Employee Name is:", j)
#     print("Statement-2: Employee Name is:", j)
#     print("Statement-3: Employee Name is:", j)
#     print("Statement-4: Employee Name is:", j)
#     print("Statement-5: Employee Name is:", j, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("USING while-else block")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "XYZNew emp-1", "emp-4", "XYZNew emp-2", "emp-5", "emp-3", "emp-6"]
print("my_list: ", my_list, end="\n\n")

# REQUIREMENT: Check whether New employee names are present or not
# if found print "FOUND"
# else print "NOT FOUND"
# NOTE: if one employee found then no need to proceed for verifying other values

index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
    if j.startswith("New emp"):
        print("New Employee Found")
        break
else:
    print("No new employee found")

# for j in my_list:
#     if j.startswith("New emp"):
#         print("New Employee Found")
#         break
# else:
#     print("No new employee found")

# How 'for-else' works?
# Feature-1:  after completing for-loop, it will execute 'else-block'
# Feature-2:   'break' will not only comeout from  for-loop, it will also not execute else-block

print("#"*40, end="\n\n")
##############################

print("# while-loop and if-block difference")
print("-"*20)
# -----------------
x = 0
if x < 5:
    print("Inside if block: Value of x is:", x)


while x < 5:
    print("Inside while-block: Value of x is :", x)
    x = x + 1

print("#"*40, end="\n\n")
##############################
