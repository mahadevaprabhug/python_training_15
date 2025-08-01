"""
https://docs.python.org/3/reference/datamodel.html#special-method-names

About __ double underscore names
- __ double underscore names are system defined. which means
    it fixed or mapped. Example + will call __add__ only
- Few __ names are given to methods which is coming from 'object' class
- Few __ names are given to operators like for  + =  __add__, for - = __sub__
- Few __ names are given to functions like len() = __len__
"""
print("Supporting + operator:")
print("-"*20)
# -----------------

class Employee:
    def store_name(self, name):
        self.name = name
    def get_name(self):
        return self.name
    def __add__(self, second_object): # self = e1, second_object = e2
        add_result = self.get_name() + second_object.get_name()
        return add_result


e1 = Employee()
e1.store_name("emp-1")

e2 = Employee()
e2.store_name("emp-2")

concat_result = e1 + e2 # e1.__add__(e2)
print("concat_result =", concat_result)

print("#"*40, end="\n\n")
##############################


print("Support len() function:")
print("-"*20)
# -----------------

class Employee:
    def store_name(self, name):
        self.name = name
    def get_name(self):
        return self.name
    def __add__(self, second_object): # self = e1, second_object = e2
        add_result = self.get_name() + second_object.get_name()
        return add_result
    def __len__(self):
        name = self.get_name()
        return len(name)


e1 = Employee()
e1.store_name("emp-1")

e2 = Employee()
e2.store_name("emp-2")

concat_result = e1 + e2 # e1.__add__(e2)
print("concat_result =", concat_result, end="\n\n")

print("Length of e1:", len(e1)) # e1.__add__()
print("Length of e2:", len(e2)) # e2.__add__()

print("#"*40, end="\n\n")
##############################

