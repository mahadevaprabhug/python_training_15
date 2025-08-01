"""
program on databases

Problem statement:

Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression

then

send extracted data to database
"""

"""
How to communicate with databases in python?
- For almost all databases, we have a libraries

Example:
    MySQL -> library is mysql.connector
    Sqlite -> library is sqlite3
    monogodb -> library pymongo
"""

"""
We need database.
    - We can use SQLite database
    - SQLite lightweight database
    - SQLite database will not run any server
    - SQLite database is just a file. We can run complete SQL queries on this database.
"""

"""
How to install and communicate with SQLite database?

2 OPTIONS:
OPTION-1: We can install SQLIte database software
OPTION-2: WITHOUT installing SQLIte database software,
                using python library 'sqlite3', we can create 
                and communicate with SQLite database
"""

print("Create database and table")
print("-"*20)
# -----------------

import sqlite3

my_db_connection = sqlite3.connect("mydatabase.db")
my_cursor = my_db_connection.cursor()
my_query = """
CREATE TABLE IF NOT EXISTS mytable(
IP VARCHAR(100),
DATE VARCHAR(100),
URL VARCHAR(100)
)
"""
my_cursor.execute(my_query)

print("Database 'mydatabase.db' and table 'mytable' created")

print("#"*40, end="\n\n")
##############################

print("Get data from sample_data.txt")
print("-"*20)
# -----------------

my_sample_data_file_handle = open(file="sample_data.txt", mode="r")
file_contents = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(file_contents)

print("#"*40, end="\n\n")
##############################

print("Extract IP, DATE, URL and write to database")
print("-"*20)
# -----------------
import re
for each_line in file_contents:
    match_result = re.match(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-z]{3}/\d{4}).*(http[s]?://[a-z./A-Z_0-9?]+)", each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_query = f"INSERT INTO mytable VALUES('{ip}', '{dt}', '{url}')"
        print("Executing query:", my_query)
        my_cursor.execute(my_query)
        print("Query executed:", my_cursor.rowcount)
        print("One record inserted", end="\n\n")

my_db_connection.commit()
print("All records inserted.Please check your database")

print("#"*40, end="\n\n")
##############################

print("Get data from database")
print("-"*20)
# -----------------

my_query = "SELECT * FROM mytable"
my_cursor.execute(my_query)

my_db_result = my_cursor.fetchall()
print("my_db_result:", my_db_result)

my_db_connection.close()
print("DB connection closed")

print("#"*40, end="\n\n")
##############################
