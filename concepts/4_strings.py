"""
Strings:
        - We have option to store text data like name, email-id, word, sentence etc
        - Automatically index number will be assigned to each character
"""

print("Strings PART-1:")
print("-"*20)
# -----------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S HEIGHT IS XYZ" (" represents inch)"""
d = '''PERSON'S HEIGHT IS XYZ" (" represents inch)'''
e = 'PERSON\'S'

# in all above cases. it will create 'str' class cubicle/object
# and store the values

print(a, b, c, d, e, sep='\n')
# Default sep="ONE-SPACE"
# 'sep' will put one-space between each value


print("#"*40, end="\n\n")
##############################

print("Strings PART-2:")
print("-"*20)
# -----------------

my_file_path_1 = "D:\newfolder\test.py"
# Inside string, few characters with \ has special-purpose/meaning
# like \n will get replaced with newline, \t will get replaced with tab-space

my_file_path_2 = r"D:\newfolder\test.py"
# r - > raw string, no special meaning for any character with \ like \n,\t etc will come as it is

my_file_path_3 = repr(my_file_path_1)

print("my_file_path_1:", my_file_path_1, end="\n\n")
print("my_file_path_2:", my_file_path_2, end="\n\n")
print("my_file_path_3:", my_file_path_3, end="\n\n")

print("#"*40, end="\n\n")
##############################


print("Strings PART-3:")
print("-"*20)
# -----------------

x = 10
y = 20
my_string = f"Value of x is {x} and value of y is {y}"
# f-> format
# f -> will replace {variable_name} with value

print("Value of x:", x, end="\n\n")
print("Value of y:", y, end="\n\n")
print("Value of my_string:", my_string, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("Strings PART-4:")
print("Indexes: Each character will be having index number")
print("4 things we can do with index numbers:")
print("1 thing we can do with index number is: We can access each character")
print("-"*20)
# -----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-1 in 5_strings.xlsx
print("Character at 0th index using positive index number:", my_string[0])
print("Character at 0th index using negative index number:", my_string[-8])


print("#"*40, end="\n\n")
##############################

print("Strings PART-5:")
print("Indexes: Each character will be having index number")
print("4 things we can do with index numbers:")
print("2nd thing we can do with index number is: We can get substring/slicing")
print("-"*20)
# -----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-2 in 5_strings.xlsx
print("substring from index-1 to 6 using positive index number:", my_string[1:6])
print("substring from index-1 to 6 using negative index number:", my_string[-7:-2], end="\n\n")
# Here,
#   - character at start index will be included in the substring
#   - character at end index will be excluded in the substring
#       if we want character at 6 then we need to provide 7 as end index

print("substring from BEGINNING to 6 using positive index number:", my_string[:6])
print("substring from BEGINNING to 6 using negative index number:", my_string[:-2], end="\n\n")

print("substring from index-1 to END using positive index number:", my_string[1:])
print("substring from index-1 to END using negative index number:", my_string[-7:], end="\n\n")

print("#"*40, end="\n\n")
##############################

print("Strings PART-6:")
print("Indexes: Each character will be having index number")
print("4 things we can do with index numbers:")
print("3rd thing we can do with index number is: We can get skip characters in between (STEP VALUE)")
print("-"*20)
# -----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-3 in 5_strings.xlsx
print("substring from index-1 to 6 using positive index number:", my_string[1:6:2])
print("substring from index-1 to 6 using negative index number:", my_string[-7:-2:2], end="\n\n")
# Here,
#   - character at start index will be included in the substring
#   - character at end index will be excluded in the substring
#       if we want character at 6 then we need to provide 7 as end index
#   - After index-1, give me every 2nd character till index-6

print("substring from BEGINNING to 6 using positive index number:", my_string[:6:2])
print("substring from BEGINNING to 6 using negative index number:", my_string[:-2:2], end="\n\n")
# from beginning to 6, give me every 2nd character

print("substring from index-1 to END using positive index number:", my_string[1::2])
print("substring from index-1 to END using negative index number:", my_string[-7::2], end="\n\n")
# from index-1 to 6, give me every 2nd character

print("#"*40, end="\n\n")
##############################

print("Strings PART-7:")
print("Indexes: Each character will be having index number")
print("4 things we can do with index numbers:")
print("4th thing we can do with index number is: We can traverse in reverse order")
print("-"*20)
# -----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# reverse order steps
# Example: index 6 to 1 in reverse direction
# Steps are:
# Step-1: Start index should be 6
# Step-2: End index should be 1
# Step-3: Step value should be -ve, here it is -1
# IMPORTANT: If we miss one step also, we will get EMPTY string

# Refer example-4 in 5_strings.xlsx
print("substring from index-6 to 1 using positive index number:", my_string[6:1:-1])
print("substring from index-6 to 1 using negative index number:", my_string[-2:-7:-1], end="\n\n")
# Here,
#   - character at start index-6 will be included in the substring
#   - character at end index-1 will be excluded in the substring
#       if we want character at 1 then we need to provide 0 as end index

print("substring from index-6 to 1 using positive index number:", my_string[6:1:-2])
print("substring from index-6 to 1 using negative index number:", my_string[-2:-7:-2], end="\n\n")
# from index-6 to 1, give me every 2nd character

print("#"*40, end="\n\n")
##############################

# -----------------
# Official Documentation:
# -----------------
# https://docs.python.org/3/
# https://docs.python.org/3/library/index.html
# https://docs.python.org/3/reference/index.html
##############################

print("Strings PART-8:")
print("METHODS present inside 'str' class")
print("-"*20)
# -----------------

print(dir(str))

print("#"*40, end="\n\n")
##############################

print("DATA: cubicle-a")
print("-"*20)
# -----------------

cubicle_a = "Hi"
print(cubicle_a)

print("#"*40, end="\n\n")
##############################

print("METHODS: cubicle-a")
print("-"*20)
# -----------------

print(dir(cubicle_a))

print("#"*40, end="\n\n")
##############################


print("DATA: cubicle-b")
print("-"*20)
# -----------------

cubicle_b = "Hello"
print(cubicle_b)

print("#"*40, end="\n\n")
##############################

print("METHODS: cubicle-b")
print("-"*20)
# -----------------

print(dir(cubicle_b))

print("#"*40, end="\n\n")
##############################


print("Convert to uppercase method")
print("-"*20)
# -----------------

my_string = "wel come"
print("my_string:", my_string, end="\n\n")

converted_string = my_string.upper()
print("converted_string:", converted_string, end="\n\n")

print("#"*40, end="\n\n")
##############################
