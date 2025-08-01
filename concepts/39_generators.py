"""
Generators: We can create values/objects whenever we required, instead of keeping all values in
list/tuple/ or any other collection which is waste of memory if we don't need all values at a time.

Example: assume we need to process 10 employee details, one by one,
Here, instead of keeping all 10 employee names in list/tuple/ or any other collection,
we can generate/create each employee details whenever we want
"""

print("WITHOUT using generators")
print("-"*20)
# -----------------

def my_square_function(my_list):
    results = []
    for item in my_list:
        results.append(item * item)
    return results

L = [10, 20, 30, 40, 50]
squared_list = my_square_function(L)
print("squared_list", squared_list, end="\n\n")

# Assume we need one squared value at a time,
for each_value in squared_list:
    print("Each Value:", each_value)

print("#"*40, end="\n\n")
##############################

# -----------------
# Generator
# -----------------
# In above example, since we want to print one value at a time
# so, all squared, no need to put in squared_list, instead we can
#   create when for-loop asks during every iteration
##############################

print("USING generators")
print("-"*20)
# -----------------

def my_square_function(my_list):
    for item in my_list:
        yield item * item

L = [10, 20, 30, 40, 50]
squared_list = my_square_function(L)
print("squared_list", squared_list, end="\n\n")

# Assume we need one squared value at a time,
for each_value in squared_list:
    print("Each Value:", each_value)

print("#"*40, end="\n\n")
##############################
