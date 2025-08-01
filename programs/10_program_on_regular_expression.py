"""
Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression
"""
print("Get data from sample_data.txt")
print("-"*20)
# -----------------

my_sample_data_file_handle = open(file="sample_data.txt", mode="r")
file_contents = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(file_contents)

print("#"*40, end="\n\n")
##############################

print("Check whether it is IP address line or not")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"123.123.123.123", each_line)
    print("Each Line:", each_line)
    print("Match Result:", match_result, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("print only IP address line using exact IP")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"123.123.123.123", each_line)
    if match_result is not None:
        print("Each Line:", each_line)
        print("Match Result:", match_result, end="\n\n")

print("#"*40, end="\n\n")
##############################

print("print only IP address line using IP Address PATTERN")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    # match_result = re.match("\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d", each_line)
    # OR
    # match_result = re.match("\d{3}\.\d{3}\.\d{3}\.\d{3}", each_line)
    # OR
    match_result = re.match(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", each_line)
    if match_result is not None:
        print("Each Line:", each_line)
        print("Match Result:", match_result, end="\n\n")

# COMMENT
r"""
IDENTIFIERS:
\d -> any ONE digit between 0 to 9
\D -> any ONE non-digit. any character except 0 to 9
\s -> one space
\S -> Except space, any character
\w -> [a-zA-Z0-9_] any one character in this group
\W -> [^a-zA-Z0-9_]  any characters, Excluding these characters
 [a-zA-Z0-9_] -> same as \w
 [0-9] -> any digit between 0 to 9
 [a0c9xt] -> any one character in this group
 . -> to represent any ONE any character
 \. -> exact DOT(.) 

Modifiers:
* -> use * to make 0 or more times
+ -> use + to make 1 or more times
? -> use ? to make 0 or 1 time

Quantifiers:
\d{3} -> \d,  3 numbers i.e \d\d\d
\d{1,3} -> \d, it can be 1 number, 2 numbers or 3 numbers 
"""

r"""
# Example-1:

[ea] -> any one character in this group

Pattern:
r[ea]d

rd # NOT MATCH
red # MATCH
rad # MATCH
read # NOT MATCH
raed # NOT MATCH
raaaaaeeed # NOT MATCH
reeeeeaaad # NOT MATCH
"""

r"""
# Example-2:

[ea]+ -> minimum one or more time 'e' or 'a'

Pattern:
r[ea]+d

rd # NOT MATCH
red # MATCH
rad # MATCH
read # MATCH
raed # MATCH
raaaaaeeed # MATCH
reeeeeaaad # MATCH
"""

r"""
# Example-3:

[ea]* -> 0 or more time 'e' or 'a'

Pattern:
r[ea]*d

rd # MATCH
red # MATCH
rad # MATCH
read # MATCH
raed # MATCH
raaaaaeeed # MATCH
reeeeeaaad # MATCH
"""


r"""
# Example-4:

[ea]? -> 0 or one time 'e' or 'a'

Pattern:
r[ea]*d

rd # MATCH
red # MATCH
rad # MATCH
read # NOT MATCH
raed # NOT MATCH
raaaaaeeed # NOT MATCH
reeeeeaaad # NOT MATCH
"""

r"""
# Example-5:

(ea) -> exact word 'ea'

Pattern:
r(ea)d

rd # NOT MATCH
red # NOT MATCH
rad # NOT MATCH
read # MATCH
raed # NOT MATCH
raaaaaeeed # NOT MATCH
reeeeeaaad # NOT MATCH
"""

r"""
# Example-6:

(ea)+ -> one or more time, exact word 'ea'

Pattern:
r(ea)+d

rd # NOT MATCH
red # NOT MATCH
rad # NOT MATCH
reaeaeaeaead # MATCH
raeaeaeaed # NOT MATCH
raaaaaeeed # NOT MATCH
reeeeeaaad # NOT MATCH
"""

r"""
# Example-7:

(ea)? -> 0 or 1 time, exact word 'ea'

Pattern:
r(ea)?d

rd # MATCH
red # NOT MATCH
rad # NOT MATCH
read # MATCH
reaeaeaeaead # NOT MATCH
raeaeaeaed # NOT MATCH
raaaaaeeed # NOT MATCH
reeeeeaaad # NOT MATCH
"""

print("#"*40, end="\n\n")
##############################

print("Extract IP")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"((\d{1,3}\.\d{1,3})\.(\d{1,3}\.\d{1,3}))", each_line)
    if match_result is not None:
        complete_ip = match_result.group(1)
        ip_first_half = match_result.group(2)
        ip_second_half = match_result.group(3)
        print("Complete IP:", complete_ip)
        print("IP First half:", ip_first_half)
        print("IP Second half:", ip_second_half, end="\n\n")

# COMMENT
r"""
put () to capture required data
- This is called group
- each group will be having number starting from 1
In above example, we have 3 groups

"""

print("#"*40, end="\n\n")
##############################

print("Extract IP, DATE")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-z]{3}/\d{4})", each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt, sep="\t\t")

# COMMENT
r"""
26/Apr/2000

pattern for 26:
---
\d\d # Strictly 2 digits
\d{2} # Strictly 2 digits
[0-9][0-9] # Strictly 2 digits
[0-9]{2} # Strictly 2 digits
\d[0-9] # Strictly 2 digits
[0-9]\d # Strictly 2 digits

\d{1,2} # Minimum one digit, maximum 2 digits
[0-9]{1,2} # Minimum one digit, maximum 2 digits
\d?\d # Minimum one digit, maximum 2 digits
[0-9]?[0-9] # Minimum one digit, maximum 2 digits
\d?[0-9] # Minimum one digit, maximum 2 digits
[0-9]?\d # Minimum one digit, maximum 2 digits
---

Pattern for 'Apr'
---
[A-Z][a-z][a-z]
# OR
[A-Z][a-z]{2}
# OR
[A-za-z]{3}
# OR
(Jan|Feb|Mar|Apr)
---
"""

print("#"*40, end="\n\n")
##############################

print("Extract IP, DATE, URL")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-z]{3}/\d{4}).*(http[s]?://[a-z./A-Z_0-9?]+)", each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url, sep="\t\t")

# COMMENT
r"""

http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF

http[s]?://[a-z./A-Z_0-9?]+

http[s]? -> s is optional
https? -> s is optional
(https)? -> exact 'https' is optional
[https]? -> 0 or 1 occurance of only ONE character in this group of character.
                it can 'h' or 't' or 'p' or 's' or 0 occurance

"""

print("#"*40, end="\n\n")
##############################

print("Extract IP anywhere in the line: Using * in GREEDY mode")
print("-"*20)
# -----------------

import re
for each_line in file_contents:
    match_result = re.match(r".*(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", each_line)
    if match_result is not None:
        ip = match_result.group(1)
        print(ip)


# COMMENT-2
r"""

"""

# COMMENT-1
r"""
match() 
    - By default, it will check beginning of the string
    - if add .*, in the beginning then it will check anywhere in the string
"""

print("#"*40, end="\n\n")
##############################

print("Extract IP anywhere in the line: Using *? in NON GREEDY mode")
print("-"*20)
# -----------------

import re
for each_line in file_contents:
    match_result = re.match(r".*?(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", each_line)
    if match_result is not None:
        ip = match_result.group(1)
        print(ip)


# COMMENT-1
r"""
match() 
    - By default, it will check beginning of the string
    - if add .*, in the beginning then it will check anywhere in the string
"""

# COMMENT-2
r"""
GREEDY
*
+
?

By default, greedy. Means, try to occupy more
"""

# COMMENT-3
r"""
NON-GREEDY
*?
+?
??

If add ? to each, then it will become non-greedy. Means, try to occupy/match less
"""

# COMMENT-4
r"""
.*\d{1,3}

Here, \d expecting minimum one, so since * is greedy, 
it will take 1st 2 numbers and only one it will give it to \d  
"""

# COMMENT-5
r"""
.*?\d{1,3}

Here, \d expecting minimum one, maximum 3. so since * is non-greedy, 
it will try to give maximum to \d  
"""

print("#"*40, end="\n\n")
##############################
