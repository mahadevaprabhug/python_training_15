"""
How to add methods

Requirement::


Here, we need to store values inside class object
    so,WE NEED CLASS OBJECT access inside method
# -------
1. Write method to store company name and head office in object/cubicle
2. Write method to get company name and head office  from object/cubicle
# -------


Here, we need to store values inside instance object
    so,WE NEED INSTANCE OBJECT access inside method
# ------------
3. write method to store name, email, phone
4. write method to get name, email, phone
5. write method to write employee details to json file
6. write method to get employee details from json file
# ------------

# Here no need of any object reference inside the method.
# ------------
7. write method to compute average salary: In short, if we pass 2 numbers
    it should take average and return the average of 2 numbers.
# ------------
"""

print("Creating own class:")
print("-"*20)
# -----------------

class Employee:
    # 1. Write method to store company name and head office in object/cubicle
    @classmethod
    def store_company_details(cls, company_name, head_office):
        cls.company_name = company_name
        cls.head_office = head_office

    # 2. Write method to get company name and head office  from object/cubicle
    @classmethod
    def get_company_details(cls):
        return {"company_name": cls.company_name, "head_office": cls.head_office}

    # 3. write method to store name, email, phone
    def __init__(self, name, email, phone=None):
        self.name = name
        self.email = email
        if phone is not None:
            self.phone = phone

    # 4. write method to get name, email, phone
    def get_employee_details(self):
        inside_object = dir(self)
        if "phone" in inside_object:
            return {"name": self.name, "email": self.email, "phone": self.phone}
        else:
            return {"name": self.name, "email": self.email}

    # 5. write method to write employee details to json file
    def write_to_json_file(self):
        inside_object = dir(self)
        if "phone" in inside_object:
            data = {"name": self.name, "email": self.email, "phone": self.phone}
        else:
            data =  {"name": self.name, "email": self.email}

        my_json_file_handle = open(file=self.name + ".json", mode="w")
        import json
        json.dump(data, my_json_file_handle)
        my_json_file_handle.close()

    # 6. write method to get employee details from json file
    def get_data_from_json_file(self):
        my_json_file_handle = open(file=self.name + ".json", mode="r")
        import json
        employee_details = json.load(my_json_file_handle)
        my_json_file_handle.close()
        return employee_details

    # 7. write method to compute average salary: In short, if we pass 2 numbers
    #     it should take average and return the average of 2 numbers.
    @staticmethod
    def compute_salary(sal1, sal2):
        return (sal1 + sal2) / 2


print("#"*40, end="\n\n")
##############################

print("Creating 2 objects")
print("-"*20)
# -----------------

e1 = Employee("emp-1", "emp-1@xyzabc.com")
# POINT-1:  Internally, to create objects 2 methods will execute
#               1st __new__ will execute, this will construct the object
#               then __init__ will execute, this is for initializing the object
#
# POINT-2: object reference 'e1' will pass to 'self'. so self is e1

e2 = Employee("emp-2", "emp-2@xyzabc.com", phone="1234")
# POINT-1: object reference 'e2' will pass to 'self'. so self is e2

print("#"*40, end="\n\n")
##############################

print("Get Employee Details")
print("-"*20)
# -----------------

print(e1.get_employee_details(), end="\n\n")
# object reference 'e1' will pass to 'self'. so self is e1

print(e2.get_employee_details(), end="\n\n")
# object reference 'e2' will pass to 'self'. so self is e2

print("#"*40, end="\n\n")
##############################

print("Store company details")
print("-"*20)
# -----------------

Employee.store_company_details("XYZ Company", "Head Office Location")
# Internally object "Employee" will be passed cls

print("#"*40, end="\n\n")
##############################

print("Get company details")
print("-"*20)
# -----------------

print(Employee.get_company_details())
# Internally object "Employee" will be passed cls

print("#"*40, end="\n\n")
##############################


print("Write both employee details to json file")
print("-"*20)
# -----------------

e1.write_to_json_file()
# e1 will be passed to self
e2.write_to_json_file()
# e2 will be passed to self

print("#"*40, end="\n\n")
##############################

print("get data from json file")
print("-"*20)
# -----------------

print(e1.get_data_from_json_file(), end="\n\n")
# e1 will be passed to self
print(e2.get_data_from_json_file(), end="\n\n")
# e2 will be passed to self

print("#"*40, end="\n\n")
##############################

print("Compute average salary")
print("-"*20)
# -----------------

s1 = 1000
s2 = 1000
avg_salary = Employee.compute_salary(s1, s2)
print("avg_salary:", avg_salary)
avg_salary = e1.compute_salary(s1, s2)
print("avg_salary:", avg_salary)

print("#"*40, end="\n\n")
##############################


# -----------------
# Accessing Instance Methods
# -----------------
# CLASS OBJECT: We can access instance method using class object
# Example:
#       Employee.get_employee_details(e1)
#
# INSTANCE OBJECT: We can access instance method using instance object
# Example:
#       e1.get_employee_details()
##############################

# -----------------
# Accessing Class Methods
# -----------------
# CLASS OBJECT: We can access class method using class object
# Example:
#       Employee.get_company_details()
#
# INSTANCE OBJECT: We can access class method using instance object
# Example:
#       e1.get_company_details() # @classmethod will pass CLASS-OBJECT to cls, not e1
##############################

# -----------------
# Accessing Static Methods
# -----------------
# CLASS OBJECT: We can access static method using class object
# Example:
#       Employee.compute_salary()
#
# INSTANCE OBJECT: We can access static method using instance object
# Example:
#       e1..compute_salary()
##############################



