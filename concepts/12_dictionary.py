"""
Dictionary:
        - We have option to store multiple values like list of employee names etc
        - We can store DUPLICATE values
        - MANUALLY we-need-to/we-have-to provide index to each value. Called KEY/VALUE
"""
print("Dictionary PART-1")
print("How to store values")
print("-"*20)
# -----------------

# FOR KEY: We can use IMMUTABLE values int, float, string, tuple
# FOR VALUES: We can store any type of values. No restriction here

my_dictionary = {
    "duration": 5,
    "course": "python",
    "mode": ["online", "offline"],
    "trainer": {"fname": "abc", "lname":"xyz"}
}
print(my_dictionary)

print("#"*40, end="\n\n")
##############################

print("Dictionary PART-2")
print("Access each value using KEY")
print("-"*20)
# -----------------

my_dictionary = {
    "duration": 5,
    "course": "python",
    "mode": ["online", "offline"],
    "trainer": {"fname": "abc", "lname":"xyz"}
}
print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"], end="\n\n")
print("Course:", my_dictionary["course"], end="\n\n")
print("Mode:", my_dictionary["mode"], end="\n\n")
print("Trainer:", my_dictionary["trainer"], end="\n\n")

print("#"*40, end="\n\n")
##############################

print("Dictionary PART-3")
print("METHODS present inside 'dict' class")
print("-"*20)
# -----------------

print(dir(my_dictionary))
# OR
# print(dir(dict))

print("#"*40, end="\n\n")
##############################

print("Dictionary PART-4")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# -----------------


my_dictionary = {
    "duration": 5,
    "course": "python",
}
print("my_dictionary:", my_dictionary, end="\n\n")

# -------------
# ADD/UPDATE: Same procedure
# -------------
# If key present then update
# If key not present then add

my_dictionary["mode"] = "offline"
print("my_dictionary after adding/updating 'mode':", my_dictionary, end="\n\n")

# OR

another_dictionary = {"location": "xyz location"}
print("another_dictionary:", another_dictionary, end="\n\n")

my_dictionary.update(another_dictionary)
print("my_dictionary after adding/updating another_dictionary:", my_dictionary, end="\n\n")
##############################

# -------------
# Remove
# -------------
my_dictionary.pop("mode")
print("my_dictionary after removing 'mode':", my_dictionary, end="\n\n")

my_dictionary.popitem()
print("my_dictionary after removing last key/value:", my_dictionary, end="\n\n")
##############################

print("#"*40, end="\n\n")
##############################
