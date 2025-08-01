"""
Exceptions Handling: If any line in the program, throwing error then program will terminate abruptly.
We can handle that.
"""

# print("WITHOUT handling exceptions:")
# print("-"*20)
# # -----------------
#
# a = 10
# b = 0
# result = a/b
# print("result:", result)
#
# print("#"*40, end="\n\n")
# ##############################


print("Handling Exceptions: try-except")
print("-"*20)
# -----------------

try:
    # put your code here
    # -  if any error comes in that code, it will not terminate, instead control will goto 'except' block
    #       and execute 'except-block'
    # - If no error, 'except' block will not execute
    pass
except:
    pass
    # Here, Write a code to take care error occurred in try-block.

print("#"*40, end="\n\n")
##############################

print("Handling Exceptions: try-except with example")
print("-"*20)
# -----------------

try:
    a = 10
    b = 0
    result = a/b # Program will not terminate here, instead control passed except block
    print("result:", result)
except:
    print("Reached except block")
    print("Some error occurred in try-block")

print("#"*40, end="\n\n")
##############################

# -----------------
# How exceptions handling works?
# -----------------
# - We need to have exception classes for each and every error
#   we are planning to handle using try-except
#
# - If we DON't have exception class for any type of error
#   then we CAN'T handle using 'try-except' block. So,
#   if 'except' block will not be able to handle then
#   Even though we have code in try-except block
#   program will terminate. Because we DON'T have exception
#   class for that error, so except block will not be able to understand/handle/accept
#
# - Few exception classes are present in builtins
#
# - default 'except-block' will be able to handle any exceptions
#   which is present builtin exception classes
#
# - To handle, any other type of exception, we need write exception classes
#   so that we can handle using try-except block
#
# - Most of the libraries will also provide exception classes
#   those class we can mention in 'except-block' to handle.
#
# - 'Exception' class is super class for all exception classes.
#
# - We can specify class name in 'except' block
#
##############################

print("Handling Exceptions: try-except with class names")
print("-"*20)
# -----------------

try:
    a = 10
    b = 0
    result = a/b # Program will not terminate here, instead control passed except block
    print("result:", result)
except ZeroDivisionError: # This is 1-way to specify class name
    print("Reached except block")
    print("ZeroDivisionError occurred in try- block")
except NameError as ne:  # This is 2nd-way to specify class name where we are storing error class object
    print("Reached except block")
    print("NameError occurred in try- block")
    print("Error Message is:", ne)
except Exception as e:
    print("Reached except block")
    print("Error message is:", e)

print("#"*40, end="\n\n")
##############################

print("Total 4 blocks we can use in exception handling")
print("1) try-block, 2) except-block 3) else-block 4) finally-block")
print("-"*20)
# -----------------

try:
    print("Reached try block", end="\n\n")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w") # ERROR
except Exception as e:
    print("Reached except block")
    print("Error message is:", e)
    print("In this except block, we are writing logic to solve file open error")
    print("like file-not-found, permission-error etc", end="\n\n")
else:
    print("Reached else block", end="\n\n")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
finally:
    print("Reached finally block")
    try:
        print("Closing file handle")
        my_file_handle.close()
    except Exception as e:
        print("Not able to close file handle")
        print("Error message is:", e, end="\n\n")

# about else-block :
#   - if try success then else-block
#   - if try failed then    except-block
# NOTE: both will not execute, any one block will execute

# about finally-block
#   - if try-block success/failed but finally-block will execute
#   - if except-block success/failed but finally-block will execute
#   - if else-block success/failed but finally-block will execute
#  NOTE: finally block will execute in case of success as well as failure
#   of any block

print("#"*40, end="\n\n")
##############################

print("Testing how to import error class from library")
print("-"*20)
# -----------------

import json
try:
    print("Reached try block", end="\n\n")
    # raise json.decoder.JSONDecodeError('','',1)
except json.decoder.JSONDecodeError as e:
    print("Reached except block")
    print("Error message is:", e)

print("#"*40, end="\n\n")
##############################


print("User Defined Exception Classes Example:")
print("-"*20)
# -----------------

# Mandatory Step: Our class should be sub-class of 'Exception' class
#                           OR if some classes are already sub class of 'Exception' class
#                           then we can also extend that class

class MyError(Exception):
    def debug(self):
        return "Debug Procedure"
    def help(self):
        return "Help Procedure"


try:
    x = 10
    if x == 10:
        raise MyError("Here value of x is 10 so throwing MyError")
    if x > 10:
        raise MyError("Here value of x is greater 10 so throwing MyError")
    if x < 10:
        raise MyError("Here value of x is less than 10 so throwing MyError")
except MyError as e:
    print("Reached MyError except block")
    print("Error message is:", e)
    print("Debug Procedure:", e.debug())
    print("Help Procedure:", e.help())

print("#"*40, end="\n\n")
##############################
