"""
Numbers:
        - We have option to numbers like int value, float value, 10, 12.5 etc
"""

print("Number Example:")
# print("------------------")
print("-"*20) # one character in string, which is getting repeated 20 times
# -----------------

a = 10
b = 12.5
c = a + b
print("Value of a:", a)
print("Value of b:", b)
print("Value of c:", c)

print("#"*40, end="\n\n") # put double \n at the end of print. default end="\n"
##############################

print("IMMUTABLE Example:")
# print("------------------")
print("-"*20) # one character in string, which is getting repeated 20 times
# -----------------

a = 10
print("Value present inside cubicle-a:", a)
print("Memory Address or ReferenceID of cubicle-a:", id(a), end="\n\n")

a = 100
# IMMUTABLE, SO it will create new cubicle and store value 100,
# and 'a' will refer this cubicle. previous cubicle gone for cleanup.
print("Value present inside cubicle-a:", a)
print("NEW Memory Address or ReferenceID of cubicle-a:", id(a), end="\n\n")

print("#"*40, end="\n\n") # put double \n at the end of print. default end="\n"
##############################

