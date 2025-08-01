"""
Inheritance:
1. multilevel inheritance
2. multiple inheritance

In this section,
1. multilevel inheritance

Example,
Add below method to builtin list class
1. add my course name method
2. get my course name method
"""

print("Create new class extending list")
print("-"*20)
# -----------------

class MyList(list):
    """
    Whatever there in list class will come here and those methods will work
    and also with that, below 2 methods also work
    """
    def add_my_course_name(self, index_no, course_name):
        self.insert(index_no, course_name)
    def get_my_course_name(self, index_no):
        return self[index_no]

print("#"*40, end="\n\n")
##############################



print("Create new list")
print("-"*20)
# -----------------

my_list = MyList([100, 200, "C++"])
print("my_list:", my_list)

my_list.append("Java")
print("my_list after using append(Java):", my_list)

my_list.add_my_course_name(1, "python")
print("my_list after callling add_my_course method:", my_list)

print("Course Name:", my_list.get_my_course_name(index_no=1))

print("#"*40, end="\n\n")
##############################


