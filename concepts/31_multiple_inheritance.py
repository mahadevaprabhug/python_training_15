"""
multiple inheritance: We can merge/take functionalities from multiple classes to
single class
"""

print("Creating Class")
print("-"*20)
# -----------------

# Assume, This is existing class - 1
class Salary:
    def store_salary(self, salary):
        self.salary = salary
    def get_salary(self):
        return self.salary

# Assume, This is existing class - 2
class Tax:
    def store_tax(self, tax):
        self.tax = tax
    def get_tax(self):
        return self.tax


# NEW REQUIREMENT : Create class using below functionalities
# 1. add / get salary
# 2. add / get tax
# 3. add /get employee_name

# 1. add / get salary # We can make use of SALARY class
# 2. add / get tax # We can make use of TAX class
# 3. add /get employee_name

class Employee(Salary, Tax): # Inheriting from multiple classes
    def store_name(self, name):
        self.name = name
    def get_name(self):
        return self.name

print("#"*40, end="\n\n")
##############################

print("Create object and access methods")
print("-"*20)
# -----------------

e1 = Employee()

e1.store_salary(20000)
e1.store_tax(100)
e1.store_name("emp-1")

print("name:", e1.get_name())
print("Salary:", e1.get_salary())
print("Tax:", e1.get_tax())

print("#"*40, end="\n\n")
##############################

print("Method ResolutionOrder:")
print("When we access method from e1, It will look for methods in below classes, and below order")
print("-"*20)
# -----------------

print(Employee.mro())

print("#"*40, end="\n\n")
##############################
