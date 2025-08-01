"""
Conditional Statement IF Statement: We can execute block of code based on the condition
"""

print("Using 'if-block'")
print("-"*20)
# -----------------

x = 10

if x == 10:
    print("statement-1: Value of x is 10")
    print("statement-2: Value of x is 10")
    print("statement-3: Value of x is 10")
    print("statement-4: Value of x is 10")
    print("statement-5: Value of x is 10")

if x > 10:
    print("statement-1: Value of x is greater than 10")
    print("statement-2: Value of x is greater than 10")
    print("statement-3: Value of x is greater than 10")
    print("statement-4: Value of x is greater than 10")
    print("statement-5: Value of x is greater than 10")

if x < 10:
    print("statement-1: Value of x is less than 10")
    print("statement-2: Value of x is less than 10")
    print("statement-3: Value of x is less than 10")
    print("statement-4: Value of x is less than 10")
    print("statement-5: Value of x is less than 10")

print("#"*40, end="\n\n")
##############################

print("Using 'if-elif-block'")
print("-"*20)
# -----------------

x = 10

if x == 10:
    print("statement-1: Value of x is 10")
    print("statement-2: Value of x is 10")
    print("statement-3: Value of x is 10")
    print("statement-4: Value of x is 10")
    print("statement-5: Value of x is 10")

elif x > 10:
    print("statement-1: Value of x is greater than 10")
    print("statement-2: Value of x is greater than 10")
    print("statement-3: Value of x is greater than 10")
    print("statement-4: Value of x is greater than 10")
    print("statement-5: Value of x is greater than 10")

elif x < 10:
    print("statement-1: Value of x is less than 10")
    print("statement-2: Value of x is less than 10")
    print("statement-3: Value of x is less than 10")
    print("statement-4: Value of x is less than 10")
    print("statement-5: Value of x is less than 10")

print("#"*40, end="\n\n")
##############################

print("Using 'if-elif-else-block'")
print("-"*20)
# -----------------

x = 10

if x == 10:
    print("statement-1: Value of x is 10")
    print("statement-2: Value of x is 10")
    print("statement-3: Value of x is 10")
    print("statement-4: Value of x is 10")
    print("statement-5: Value of x is 10")

elif x > 10:
    print("statement-1: Value of x is greater than 10")
    print("statement-2: Value of x is greater than 10")
    print("statement-3: Value of x is greater than 10")
    print("statement-4: Value of x is greater than 10")
    print("statement-5: Value of x is greater than 10")

else:
    print("statement-1: Value of x is less than 10")
    print("statement-2: Value of x is less than 10")
    print("statement-3: Value of x is less than 10")
    print("statement-4: Value of x is less than 10")
    print("statement-5: Value of x is less than 10")

print("#"*40, end="\n\n")
##############################

print("if-block with strings")
print("-"*20)
# -----------------

my_string = "Python"
print("my_string: ", my_string, end="\n\n")

if (my_string == "Python") or ("th" in my_string) and ("on" in my_string):
    print("All conditions are true")

print("#"*40, end="\n\n")
##############################

print("if-block with list/tuple/any-other-collections")
print("-"*20)
# -----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list: ", my_list, end="\n\n")

if "emp-3" in my_list:
    print("Employee name 'emp-3' is present in the list")

print("#"*40, end="\n\n")
##############################


print("if-block with dictionary")
print("-"*20)
# -----------------

my_dictionary = {"course": "python", "mode": "online"}
print("my_dictionary: ", my_dictionary, end="\n\n")

# >>> my_dictionary.keys()
# dict_keys(['course', 'mode'])
if "course" in my_dictionary.keys():
    print("KEY 'course' is present in the dictionary")

# >>> my_dictionary.values()
# dict_values(['python', 'online'])
if "python" in my_dictionary.values():
    print("VALUE 'python' is present in the dictionary")

# >>> my_dictionary.items()
# dict_items([('course', 'python'), ('mode', 'online')])
if ('course', 'python') in my_dictionary.items():
    print("Both key 'course' and value 'python' are present in the dictionary")

print("#"*40, end="\n\n")
##############################
