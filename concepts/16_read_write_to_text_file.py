"""
Read and write to text file like .txt, .log, .mylog

For other types of file like xlsx, csv, etc., we have libraries
"""

"""
If we want to read and write to text file
then
We need to follow 3 steps
Step-1: Connect to file
Step-2: Read and write to text file
Step-3: Disconnect from file
"""

"""
We have functions for all 3 steps

Step-1: Connect to file
    - open() function
Step-2: Read and write to text file
    - FOR WRITING: 1) write 2) writelines 3) print-function
    - FOR READING: 1) read 2) readlines 3) readline
Step-3: Disconnect from file
    - close() function
"""

print("All write operations")
print("-"*20)
# -----------------

# Step-1: Connect to file
my_file_handle = open(file="my_out_file.txt", mode="w")
# mode 'w':
#           - Write only mode,
#           - It will create new file
#           - IMPORTANT: It will erase existing file content
# mode 'r:
#           - Read only mode,
#           - It will create NOT new file
# mode 'a':
#           - Append only mode,
#           - It will create new file, if file not present




# Step-2: write to text file

# our data
x = 10
y = "python"

# 1-WAY
# 1) write() method: which takes one string
my_file_handle.write(str(x) + "\n")
my_file_handle.write(y + "\n")

# 2-WAY
# 2) writelines() method: which takes any collection like list, tuple etc
L = [str(x)+"\n", y+"\n"]
my_file_handle.writelines(L)

# 3-WAY:
# 3) print-function:
print(x, y, 20, "Java", sep="\n", file=my_file_handle)

# Step-3: Disconnect from file
my_file_handle.close()

print("""
Created my_out_file.txt, Please check
""")

print("#"*40, end="\n\n")
##############################

print("Reading from file using 1) read")
print("-"*20)
# -----------------

# Step-1: Connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read text file
file_contents = my_file_handle.read()
# read() will return entire file content in ONE-string
print("file_contents:", file_contents, end="\n\n")
print("file_contents in raw format:", repr(file_contents), end="\n\n")

# Step-3: Disconnect from file
my_file_handle.close()

print("#"*40, end="\n\n")
##############################


print("Reading from file using 2) readlines")
print("-"*20)
# -----------------

# Step-1: Connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read text file
file_contents = my_file_handle.readlines()
# readlines() will return entire file content in list
print("file_contents:", file_contents, end="\n\n")

# Step-3: Disconnect from file
my_file_handle.close()

print("#"*40, end="\n\n")
##############################


print("Reading from file using 3) readline")
print("-"*20)
# -----------------

# Step-1: Connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read text file
file_contents = my_file_handle.readline()
# readline() will return one line
print("1st Line:", file_contents, end="\n\n")

file_contents = my_file_handle.readline()
# readline() will return one line
print("2nd Line:", file_contents, end="\n\n")

file_contents = my_file_handle.readline()
# readline() will return one line
print("3rd Line:", file_contents, end="\n\n")

# Step-3: Disconnect from file
my_file_handle.close()

print("#"*40, end="\n\n")
##############################

print("Reading from file using 4) read line by line using for-loop")
print("-"*20)
# -----------------

# Step-1: Connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")


# Step-2: Read text file
for each_line in my_file_handle: #
    print("Each_line:", each_line)

# Step-3: Disconnect from file
my_file_handle.close()

print("#"*40, end="\n\n")
##############################
