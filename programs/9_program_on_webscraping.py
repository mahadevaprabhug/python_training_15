"""
Webscraping using beautifulsoup4

Documentation: https://pypi.org/project/beautifulsoup4/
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


print("Create beautifulsoup4 object with website_data")
print("-"*20)
# -----------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(website_data, "html.parser")
print(soup.prettify())

print("#"*40, end="\n\n")
##############################

print("1st title tag in entire website content")
print("-"*20)
# -----------------

title_tag = soup.title
print(title_tag) # <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
##############################

print("1st title tag inside head tag")
print("-"*20)
# -----------------

title_tag = soup.head.title
print(title_tag) # <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
##############################

print("Title tag content ")
print("-"*20)
# -----------------

title_tag_content = soup.head.title.text
print("title_tag_content:", title_tag_content) # Welcome to Python.org
print("type of title_tag_content:", type(title_tag_content)) # Welcome to Python.org

print("#"*40, end="\n\n")
##############################

print("All paragraphs")
print("-"*20)
# -----------------

all_paragraphs = soup.find_all('p')
print(all_paragraphs)

print("#"*40, end="\n\n")
##############################


print('List/tuple/dictionary/set comprehension')
print("-"*20)
# -----------------

# comprehension: We can write one line expression inside list/tuple/dictionary/set

L = [1, 2, 3, 4, 5, 6]
print("Value of L:", L)

square_of_L = [i*i    for i in L]
print("Square of L using list comprehension:", square_of_L)

square_even_nos_L = [i*i    for i in L  if i%2 == 0]
print("Square of even numbers in L using list comprehension:", square_even_nos_L)

print("#"*40, end="\n\n")
##############################

print("Taking all paragraphs content")
print("-"*20)
# -----------------

all_paragraphs_content = [each_p_tag.text  for each_p_tag in all_paragraphs]
print("all_paragraphs_content:", all_paragraphs_content)

print("#"*40, end="\n\n")
##############################


print("Main Menu")
print("-"*20)
# -----------------

main_menu = [
    soup.find(id="about").a.text,
    soup.find(id="downloads").a.text,
    soup.find(id="documentation").a.text,
    soup.find(id="community").a.text,
    soup.find(id="success-stories").a.text,
]

print(main_menu)

print("#"*40, end="\n\n")
##############################


print("All anchor tags")
print("-"*20)
# -----------------

all_anchor_tags = soup.find_all('a')
print(all_anchor_tags)

print("#"*40, end="\n\n")
##############################

print("All URLS")
print("-"*20)
# -----------------

all_urls = [each_url.get('href')        for each_url in all_anchor_tags]
print(all_urls)

print("#"*40, end="\n\n")
##############################

print("Cleaned URL")
print("-"*20)
# -----------------

cleaned_urls = [each_url         for each_url in all_urls      if each_url.startswith("http")]
print(cleaned_urls)

print("#"*40, end="\n\n")
##############################

print("Create dictionary")
print("-"*20)
# -----------------

my_dictionary = {
"website_title": title_tag_content,
    "main_menu": main_menu,
    "all_paragraphs": all_paragraphs_content,
    "all_urls": cleaned_urls
}
print(my_dictionary)

print("#"*40, end="\n\n")
##############################


print("Write to web_scraping_report.json")
print("-"*20)
# -----------------

my_json_file_handle = open(file="web_scraping_report.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle)

my_json_file_handle.close()

print("Created web_scraping_report.json file")

print("#"*40, end="\n\n")
##############################
