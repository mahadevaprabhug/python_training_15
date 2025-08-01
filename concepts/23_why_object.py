"""
Why Object OR Why Object Oriented Programming

In this section, 2 terms
1. Encapsulation: To keep data/values and related functionalities/methods together
2. Abstraction: Through methods we are achieving this. End user of the class
        should know what and all methods are present in the class, how to use those methods.
        End user, need not to know how each method is implemented
"""

print("DATA inside 'str' object cubicle_a")
print("-"*20)
# -----------------

cubicle_a = "Hello"
print(cubicle_a)

print("#"*40, end="\n\n")
##############################


print("METHODS inside 'str' object cubicle_a")
print("-"*20)
# -----------------

print(dir(cubicle_a))

print("#"*40, end="\n\n")
##############################

print("DATA inside 'str' object cubicle_b")
print("-"*20)
# -----------------

cubicle_b = "Hi"
print(cubicle_b)

print("#"*40, end="\n\n")
##############################


print("METHODS inside 'str' object cubicle_b")
print("-"*20)
# -----------------

print(dir(cubicle_b))

print("#"*40, end="\n\n")
##############################
