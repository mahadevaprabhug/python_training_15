"""
Decorators: Function to keep common-logic/common-functionalities which needs
to be used all other functions
"""
print("WITHOUT Using Decorators:")
print("-"*20)
# -----------------

def add(a, b):
    print("Result is")
    print(a+b)
    print("End of the result")

def sub(a, b):
    print("Result is")
    print(a-b)
    print("End of the result")

def mul(a, b):
    print("Result is")
    print(a*b)
    print("End of the result")


add(10, 20)
sub(10, 20)
mul(10, 20)

# Here
#
# - print("Result is")
# - print("End of the result")
#
# Is getting repeated, We need to write common-functionto reuse this
# in all other functions
#

print("#"*40, end="\n\n")
##############################

print("USING Decorator Design Patterns:")
print("-"*20)
# -----------------

def my_decorator(my_function): # my_function = add
    # def decorated_function(*args, **kwargs):
    def decorated_function(x, y): # x=10, y=20
        print("Result is")
        my_function(x, y)  #add(10,20)
        print("End of the result", end="\n\n")
    return decorated_function


def add(a, b):
    print(a+b)

received_nested_function = my_decorator(add)
# received_nested_function is 'decorated_function'
received_nested_function(10, 20)

def sub(a, b):
    print(a-b)

received_nested_function = my_decorator(sub)
# received_nested_function is 'decorated_function'
received_nested_function(10, 20)

def mul(a, b):
    print(a*b)

received_nested_function = my_decorator(mul)
# received_nested_function is 'decorated_function'
received_nested_function(10, 20)

print("#"*40, end="\n\n")
##############################


print("USING Decorator Design Patterns: FINAL IMPLEMENTATION:")
print("-"*20)
# -----------------

def my_decorator(my_function): # my_function = add
    # def decorated_function(*args, **kwargs):
    def decorated_function(x, y): # x=10, y=20
        print("Result is")
        my_function(x, y)  #add(10,20)
        print("End of the result", end="\n\n")
    return decorated_function

@my_decorator
def add(a, b):
    print(a+b)

add(10, 20)

# @my_decorator will take care of executing below 2 steps
# received_nested_function = my_decorator(add)
# received_nested_function(10, 20)

@my_decorator
def sub(a, b):
    print(a-b)

sub(10, 20)
# @my_decorator will take care of executing below 2 steps
# received_nested_function = my_decorator(sub)
# received_nested_function(10, 20)

@my_decorator
def mul(a, b):
    print(a*b)

mul(10, 20)
# @my_decorator will take care of executing below 2 steps
received_nested_function = my_decorator(mul)
received_nested_function(10, 20)

print("#"*40, end="\n\n")
##############################
