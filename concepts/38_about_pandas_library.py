"""
About pandas library:
- pandas library is developed for tabular data processing
- pandas library as
    -- many functions like read_csv, read_excel, etc
    -- many classes like DataFrame, Series, etc

About 'DataFrame' class
-- 'DataFrame' class is main class in pandas library
-- 'DataFrame' class as methods related to csv, xlsx, db, tabular-data in general

Documentation:
    https://pypi.org/project/pandas/
"""

print("Inside pandas library")
print("-"*20)
# -----------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
##############################

print("Inside DataFrame class")
print("-"*20)
# -----------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
##############################

print("Create DataFrame class object and store the values")
print("-"*20)
# -----------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30], [40, 50, 60]])
print(my_df)

print("#"*40, end="\n\n")
##############################

print("Create DataFrame class object and store the values: With rows and columns names")
print("-"*20)
# -----------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30], [40, 50, 60]], index=["r1", "r2"], columns=["c1", "c2", "c3"])
print(my_df)

print("#"*40, end="\n\n")
##############################
