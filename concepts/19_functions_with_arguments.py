"""
Here, we will discuss
Case-2: How to pass values to variables present inside the function

3 ways, we can pass values to variables present inside the function

1-way: We can either directly pass values to function arguments
            OR
        We can pass values to function arguments using argument_name=Value format
        THIS TYPE FUNCTIONS ARE CALLED functions with POSITIONAL or KEYWORD arguments

2-way: We can RESTRICT to directly pass ONLY values to function arguments
        THIS TYPE FUNCTIONS ARE CALLED functions with ONLY POSITIONAL arguments

3-way: We can RESTRICT to pass values to function arguments using argument_name=Value format
        THIS TYPE FUNCTIONS ARE CALLED functions with ONLY KEYWORD arguments
"""

print("""
1-way: We can either directly pass values to function arguments
            OR
        We can pass values to function arguments using argument_name=Value format
        THIS TYPE FUNCTIONS ARE CALLED functions with POSITIONAL or KEYWORD arguments
""")
print("-"*20)
# -----------------

# name, company are called POSITIONAL or KEYWORD arguments
def employee(name, company):
    print("Name:", name)
    print("Company:", company)
    return {"name": name, "company": company}

# We can pass only values to name  and company
received_value = employee("emp-1", "comp-1")
print("Received value:", received_value)

# We can pass values to name  and company uysing argument_name=value
received_value = employee(name="emp-1", company="comp-1")
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################

print("""
2-way: We can RESTRICT to directly pass ONLY values to function arguments
        THIS TYPE FUNCTIONS ARE CALLED functions with ONLY POSITIONAL arguments
""")
print("-"*20)
# -----------------

# / -> / is just syntax to tell it is only positional argument function
# / -> we are not counting that as argument
# / -> we are not passing any values to /

# name, company are called ONLY POSITIONAL arguments
def employee(name, company, /):
    print("Name:", name)
    print("Company:", company)
    return {"name": name, "company": company}

# We can pass only values to name  and company
received_value = employee("emp-1", "comp-1")
print("Received value:", received_value)

# THIS WILL NOT WORK
# We can pass values to name  and company uysing argument_name=value
# received_value = employee(name="emp-1", company="comp-1")
# print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################


print("""
3-way: We can RESTRICT to pass values to function arguments using argument_name=Value format
        THIS TYPE FUNCTIONS ARE CALLED functions with ONLY KEYWORD arguments
""")
print("-"*20)
# -----------------

# * -> * is just syntax to tell it is only keyword argument function
# * -> we are not counting that as argument
# * -> we are not passing any values to *

# name, company are called ONLY KEYWORD arguments
def employee(*, name, company):
    print("Name:", name)
    print("Company:", company)
    return {"name": name, "company": company}

# THIS WAY OF PASSING VALUES WILL NOT WORK
# We can pass only values to name  and company
# received_value = employee("emp-1", "comp-1")
# print("Received value:", received_value)

# We can pass values to name  and company uysing argument_name=value
received_value = employee(name="emp-1", company="comp-1")
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################


