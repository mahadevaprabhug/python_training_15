"""
Program on working with tabular data using pandas library
"""

"""
Problem Statement:

Get data from below files

log_report_1.json
log_report_3.txt
log_report_4.csv
mydatabase
web_scraping_report.json

and produce consolidated report in below files

final_report.csv
final_report.xlsx
final_report.json
final_report.xml

Required Columns in final report
IP      DATE         URL        website_title       main_menu   all_paragraphs      all_urls
"""

print("my_log_report_1_df : Get data from log_report_1.json")
print("-"*20)
# -----------------

import pandas as pd
my_log_report_1_df = pd.read_json("log_report_1.json")
print(my_log_report_1_df)

print("#"*40, end="\n\n")
##############################


print("my_log_report_1_df: Making rows to column")
print("-"*20)
# -----------------

import pandas as pd
my_log_report_1_df = my_log_report_1_df.transpose() # Rotate
print(my_log_report_1_df)

print("#"*40, end="\n\n")
##############################


print("my_log_report_1_df: Get all columns")
print("-"*20)
# -----------------

print(my_log_report_1_df.columns)

print("#"*40, end="\n\n")
##############################


print("my_log_report_1_df: After Renaming all columns")
print("-"*20)
# -----------------

my_log_report_1_df.columns = ["IP", "DATE", "URL"]
print(my_log_report_1_df)

print("#"*40, end="\n\n")
##############################

print("my_log_report_3_df: Get data from log_report_3.txt")
print("-"*20)
# -----------------

my_log_report_3_df = pd.read_csv("log_report_3.txt", sep="\t")
print(my_log_report_3_df)

print("#"*40, end="\n\n")
##############################


print("my_log_report_4_df: Get data from log_report_4.csv")
print("-"*20)
# -----------------

my_log_report_4_df = pd.read_csv("log_report_4.csv")
print(my_log_report_4_df)

print("#"*40, end="\n\n")
##############################

print("my_db_data_df: Get data from mydatabase.db")
print("-"*20)
# -----------------

import sqlite3
conn = sqlite3.connect("mydatabase.db")

import pandas as pd
my_db_data_df = pd.read_sql("SELECT * FROM mytable", conn)
print(my_db_data_df)

print("#"*40, end="\n\n")
##############################

print("Web_scrap_report_df: Get data from web_scraping_report.json")
print("-"*20)
# -----------------

my_json_file_handle = open(file="web_scraping_report.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle)

my_json_file_handle.close()

print(json_file_content)

print("#"*40, end="\n\n")
##############################

print("Web_scrap_report_df: convert website_title value to list, currently it is string")
print("-"*20)
# -----------------

json_file_content["website_title"] = [  json_file_content["website_title"] ]
print(json_file_content)

print("#"*40, end="\n\n")
##############################

print("Web_scrap_report_df: Create DataFrame with json_file_content")
print("-"*20)
# -----------------

import pandas as pd
web_scraping_report_df = pd.DataFrame(json_file_content.values())
print(web_scraping_report_df)

# Example
# >>> D ={"wt":[], "ap":[], "au":[]}
# >>> D.keys()
# dict_keys(['wt', 'ap', 'au'])
# >>> D.values()
# dict_values([[], [], []])
# >>>

print("#"*40, end="\n\n")
##############################


print("Web_scrap_report_df: Rotate")
print("-"*20)
# -----------------

web_scraping_report_df = web_scraping_report_df.transpose()
print(web_scraping_report_df)

print("#"*40, end="\n\n")
##############################

print("Web_scrap_report_df: With new column names")
print("-"*20)
# -----------------

web_scraping_report_df.columns = json_file_content.keys()
print(web_scraping_report_df)

print("#"*40, end="\n\n")
##############################

# -----------------
# We have all 5 sources content in 5 variables
# -----------------
# 1. my_log_report_1_df
# 2. my_log_report_3_df
# 3. my_log_report_4_df
# 4. my_db_data_df
# 5. web_scraping_report_df
##############################

# -----------------
# We have all 5 sources content in 5 variables
# -----------------
# 1. my_log_report_1_df
# 2. my_log_report_3_df
# 3. my_log_report_4_df
# 4. my_db_data_df
# 5. web_scraping_report_df
##############################

# -----------------
# We have merge all 5
# -----------------
# Requirement:
# IP      DATE         URL        website_title       main_menu   all_paragraphs      all_urls
#
# merge 1 to 4, Append, One below the other
#
# 1. my_log_report_1_df
# 2. my_log_report_3_df
# 3. my_log_report_4_df
# 4. my_db_data_df
#
# Merge 5 with above dataframe, vertically
# 5. web_scraping_report_df
##############################

print("all_in_one_df: Merge 1 to 4 ")
print("-"*20)
# -----------------

import pandas as pd
all_in_one_df = pd.concat([my_log_report_1_df, my_log_report_3_df, my_log_report_4_df, my_db_data_df], axis=0)
print(all_in_one_df)

print("#"*40, end="\n\n")
##############################

print("Reset all_in_one_df index")
print("-"*20)
# -----------------

all_in_one_df = all_in_one_df.reset_index(drop=True)
# drop=True : drop existing index column
print(all_in_one_df)

print("#"*40, end="\n\n")
##############################

print("all_in_one_df: Merge all_in_one_df with web_scraping_report_df ")
print("-"*20)
# -----------------

import pandas as pd
all_in_one_df = pd.concat([all_in_one_df, web_scraping_report_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
##############################


print("All empty cells")
print("-"*20)
# -----------------

print(all_in_one_df.isnull())

print("#"*40, end="\n\n")
##############################

print("Total empty cells")
print("-"*20)
# -----------------

print(all_in_one_df.isnull().sum())

print("#"*40, end="\n\n")
##############################

print("Fill IP column")
print("-"*20)
# -----------------

all_in_one_df["IP"] = all_in_one_df["IP"].fillna("127.0.0.1")
print(all_in_one_df)

print("#"*40, end="\n\n")
##############################

print("Fill remaining empty Cells")
print("-"*20)
# -----------------

all_in_one_df = all_in_one_df.fillna("New Value")
print(all_in_one_df)
print("#"*40, end="\n\n")
##############################

print("Write to files")
print("-"*20)
# -----------------

all_in_one_df.to_csv("all_in_one_df.csv", index=False)
all_in_one_df.to_excel("all_in_one_df.xlsx", index=False)
all_in_one_df.to_json("all_in_one_df.json")
all_in_one_df.to_xml("all_in_one_df.xml")

print("""
Created 
all_in_one_df.csv
all_in_one_df.json
all_in_one_df.xml
all_in_one_df.xlsx
""")


print("#"*40, end="\n\n")
##############################
