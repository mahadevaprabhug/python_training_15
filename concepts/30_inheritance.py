"""
multilevel_inheritance: Extending our class only
"""

print("Creating class extending existing class")
print("-"*20)
# -----------------

# Assume, this class is already present
class Salary:
    def store_salary(self, salary):
        self.salary = salary
    def get_salary(self):
        return self.salary


# NEW REQUIREMENT:
# Add below functionalities to Salary class
# 1. add method add_tax
# 2. add method get_tax
# 3. modify get_salary to return salary-tax
# 4. add method to get old scheme salary

# Salary: superclass/parent class
# Employee: subclass/child class
class Employee(Salary):
    # 1. add method add_tax
    def add_tax(self, t):
        self.tax = t

    # 2. add method get_tax
    def get_tax(self):
        return self.tax

    # 3. modify get_salary to return salary-tax
    # POLYMORPHISM: We can use same name as super class
    def get_salary(self):
        return (self.salary - self.tax)

    # 4. add method to get old scheme salary
    def get_old_scheme_salary(self):
        # 1-way:
        old_salary = super().get_salary() # super() immediate super class
        # 2-way:
        old_salary = Salary.get_salary(self)
        return old_salary

print("#"*40, end="\n\n")
##############################

print("Create objects and access methods")
print("-"*20)
# -----------------

e1 = Employee()
e1.store_salary(20000)
e1.add_tax(100)
print("Salary:", e1.get_salary())
print("tax:", e1.get_tax())
print("Old scheme:", e1.get_old_scheme_salary())

print("#"*40, end="\n\n")
##############################

print("Method ResolutionOrder:")
print("When we access method from e1, It will look for methods in below classes, and below order")
print("-"*20)
# -----------------

print(Employee.mro())

print("#"*40, end="\n\n")
##############################
