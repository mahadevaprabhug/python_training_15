"""
Get website data and print
"""

print("Get website data and print")
print("-"*20)
# -----------------

import requests

response = requests.get("https://www.python.org/")
website_data = response.text
print(website_data)

print("#"*40, end="\n\n")
##############################
