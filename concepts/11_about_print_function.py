"""
About print function
"""

print("print function argument 'sep' - separator")
print("-"*20)
# -----------------

a = 100
b = 200
c = "java"
d = "python"

print(a, b, c, d) # default sep="ONE-SPACE". In output, it will print each value separated by space
print(a, b, c, d, sep="|") #  In output, it will print each value separated by |
print(a, b, c, d, sep="XYZ") #  In output, it will print each value separated by XYZ

print("#"*40, end="\n\n")
##############################

print("print function argument 'end'")
print("-"*20)
# -----------------

a = 100
b = 200
c = "java"
d = "python"

print(a, b, c, d) # default end="\n": After printing all the values, put \n at the end
print(a, b, c, d, end=".") # After printing all the values, put . at the end
print(a, b, c, d, end=".") # After printing all the values, put . at the end
print(a, b, c, d, end="ABC\n") # After printing all the values, put ABC\n at the end

# Total 3 arguments we can pass to print-function
# 1) sep 2) end 3) file
# 3rd option, i.e, we will discuss during file operations
print("#"*40, end="\n\n")
##############################
