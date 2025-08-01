"""
Scope of an variable
1. Local Scope
2. Enclosed Scope
3. Global Scope
4. Builtin Scope
"""

print("1. Local Scope")
print("-"*20)
# -----------------

def my_function():
    x = 10 # LOCAL Scope: We can access within this function only
    print("Variable x defined in the function and value is:", x)

my_function()

print("#"*40, end="\n\n")
##############################


print("2. Enclosed Scope")
print("-"*20)
# -----------------


def my_log_process_function():
    my_log_file_path = "sample_data.txt"
    # my_log_file_path : ENCLOSED scope variable, nested function can access this variable
    def get_ips_function():
        nonlocal my_log_file_path
        my_log_file = open(my_log_file_path, "r")
        # Do something here
    def get_date_function():
        nonlocal my_log_file_path
        my_log_file = open(my_log_file_path, "r")
        # Do something here
    def get_url_function():
        nonlocal my_log_file_path
        my_log_file = open(my_log_file_path, "r")
        # Do something here

my_log_process_function()

print("#"*40, end="\n\n")
##############################

print("3. Global Scope")
print("-"*20)
# -----------------

company_name = "XYZ Company" # Global Scope: We can access any-block/anywhere in the program
print("company_name in global:", company_name)

def my_log_process_function():
    global company_name
    print("company_name in outer function:", company_name)
    def get_ips_function():
        global company_name
        print("company_name in nested function:", company_name)
        # Do something here
    def get_date_function():
        global company_name
        print("company_name in nested function:", company_name)
        # Do something here
    def get_url_function():
        global company_name
        # Do something here
        print("company_name in nested function:", company_name)

my_log_process_function()

print("#"*40, end="\n\n")
##############################

# -----------------
# Builtin Scope:
# -----------------
# When we access any VARIABLE/FUNCTION/CLASS if not found
#   in LOCAL/ENCLOSED/GLOBAL then it will look in builtins.
#   if not present in builtins then it will throw ERROR
##############################
