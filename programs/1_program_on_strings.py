"""
PROBLEM STATEMENT:

From the given string

Extract
IP
DATE
PICS
URL

Expected Output:
-----------
123.123.123.123
26/Apr/2000
wpaper.gif
http://www.jafsoft.com/asctortf/
-----------
"""
from tokenize import endpats

print("Sample Data:")
print("-"*20)
# -----------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
print(sample_data)

print("#"*40, end="\n\n")
##############################

print("Extract IP: NOT WORKING")
print("-"*20)
# -----------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
ip = sample_data[0:15]
print(ip)

print("#"*40, end="\n\n")
##############################

print("Extract IP: 1-WAY")
print("-"*20)
# -----------------

sample_data = '123.123.1.1 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
start_index = 0
end_index = sample_data.find(" ")
ip = sample_data[start_index:end_index]
print(ip)

# Example:
# >>> # About find() method
# >>> my_string = "WEL COME"
# >>>
# >>> # Feature-
# >>> # Feature-1
# >>> my_string.find("E") # It returns, index of 1st occurance of E
# 1
# >>>
# >>> # Feature-2
# >>> my_string.find("E", 3) # start looking for 'E' which is coming after 3rd index
# 7
# >>> # Feature-3
# >>> my_string.find("COME") # returns index 'C'
# 4
# >>> # Feature-4
# >>> my_string.find("xyz") # returns -1
# -1

print("#"*40, end="\n\n")
##############################

print("Extract IP: 2-WAY")
print("-"*20)
# -----------------

sample_data = '123.123.1.1 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
sp = sample_data.split(" ")
# print("sp:",sp)
ip = sp[0]
print(ip)

# >>> # About split() method
# >>> # Feature-1
# >>> my_string = "WEL COME"
# >>>
# >>> my_string.split() # split by SPACE
# ['WEL', 'COME']
# >>>
# >>> # Feature-2
# >>> my_string.split("COM") # split by "COM"
# ['WEL ', 'E']
# >>>

print("#"*40, end="\n\n")
##############################

