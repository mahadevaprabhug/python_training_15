"""
set:
        - We have option to store multiple values like list of employee names etc
        - We can store UNIQUE values
        - NO index number will be assigned to each value
        - UN-ORDERED
"""

# -----------------
# Shortcuts
# -----------------
# strings: '', " ", ''' ''', """ """
# tuple: ()
# frozenset: No shortcut
# list = []
# set = {} # if only values present inside {} then it will create set
# dictionary: {} # if key/value pair present inside {} then it will create dictionary
##############################

print("set PART-1:")
print("Store UNIQUE values")
print("-"*20)
# -----------------

my_set = {'emp-1', 'emp-2', 'emp-1', "emp-3", "emp-1"}
print(my_set) # It ignore duplicates
# OR
my_set = set(['emp-1', 'emp-2', 'emp-1', "emp-3", "emp-1"])
print(my_set) # It ignore duplicates

print("#"*40, end="\n\n")
##############################

# -----------------
# Convert from one type to other type
# -----------------
my_set = {'emp-1', 'emp-2', 'emp-1', "emp-3", "emp-1"}
L = list(my_set)
T = tuple(L)
S = set(L)
##############################

print("set PART-2:")
print("Methods present in set class:")
print("-"*20)
# -----------------

print(dir(my_set))
# OR
# print(dir(set))

print("#"*40, end="\n\n")
##############################

print("set PART-3:")
print("Trying 'union', 'intersection', 'difference'")
print("-"*20)
# -----------------

sb_account_customers = {'emp-1', 'emp-2', 'emp-3', "emp-4"}
print("sb_account_customers:", sb_account_customers, end="\n\n")

loan_account_customers = {'emp-3', "emp-4", 'emp-5', 'emp-6'}
print("loan_account_customers:", loan_account_customers, end="\n\n")

all_customers = sb_account_customers.union(loan_account_customers)
print("all_customers:", all_customers, end="\n\n")

customers_having_both = sb_account_customers.intersection(loan_account_customers)
print("customers_having_both:", customers_having_both, end="\n\n")

customers_not_having_loan = sb_account_customers.difference(loan_account_customers)
print("customers_not_having_loan:", customers_not_having_loan, end="\n\n")

print("#"*40, end="\n\n")
##############################


print("set PART-4:")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# -----------------

sb_account_customers = {'emp-1', 'emp-2', 'emp-3', "emp-4"}
print("sb_account_customers:", sb_account_customers, end="\n\n")

# ADD
sb_account_customers.add("emp-5")
print("sb_account_customers after adding emp-5:", sb_account_customers, end="\n\n")
#  {'emp-1', 'emp-2', 'emp-4', 'emp-3', 'emp-5'}

# UPDATE
another_set = {"emp-6", "emp-7"}
print("another_set:", another_set, end="\n\n")
sb_account_customers.update(another_set)
print("sb_account_customers after updating another_set:", sb_account_customers, end="\n\n")
#  {'emp-7', 'emp-4', 'emp-3', 'emp-2', 'emp-5', 'emp-6', 'emp-1'}

# DELETE
sb_account_customers.remove("emp-6")
print("sb_account_customers after removing emp-6:", sb_account_customers, end="\n\n")

print("#"*40, end="\n\n")
##############################

