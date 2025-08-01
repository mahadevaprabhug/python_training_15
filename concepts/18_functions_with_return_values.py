"""
2 cases:
Case-1: How to access values outside the function
Case-2: How to pass values to variables present inside the function

In this program, we are discussing on,
Case-1: How to access values outside the function
"""

print("Function with ONE return value")
print("-"*20)
# -----------------

# 2 steps we need to follow to send value outside the function
# Step-1: use 'return-statement' inside function to specify values to send
# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable

def employee():
    name = "emp-1"
    company = "xyz company"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send
    return name

# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################

print("Function with returning multiple values: TUPLE")
print("-"*20)
# -----------------

# 2 steps we need to follow to send value outside the function
# Step-1: use 'return-statement' inside function to specify values to send
# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable

def employee():
    name = "emp-1"
    company = "xyz company"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send
    return (name, company)

# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################

print("Function with returning multiple values: LIST")
print("-"*20)
# -----------------

# 2 steps we need to follow to send value outside the function
# Step-1: use 'return-statement' inside function to specify values to send
# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable

def employee():
    name = "emp-1"
    company = "xyz company"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send
    return [name, company]

# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################

print("Function with returning multiple values: DICTIONARY")
print("-"*20)
# -----------------

# 2 steps we need to follow to send value outside the function
# Step-1: use 'return-statement' inside function to specify values to send
# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable

def employee():
    name = "emp-1"
    company = "xyz company"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send
    return {"name": name, "company": company}

# Step-2: Assign function call to variable, so that returned value will be
#           stored on that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
##############################
