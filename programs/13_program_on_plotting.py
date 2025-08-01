"""
seaborn Library
for plotting graphs

Documentation:
    https://pypi.org/project/seaborn/
    https://seaborn.pydata.org/
"""

print("Get data from my_monthly_expenses.xlsx")
print("-"*20)
# -----------------

import pandas as pd
my_expenses_data = pd.read_excel("my_monthly_expenses.xlsx")
print(my_expenses_data)

print("#"*40, end="\n\n")
##############################

print("Graph-1: lineplot")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_data, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
##############################


print("Graph-2: lineplot")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_data)
plt.show()

print("#"*40, end="\n\n")
##############################

print("Graph-3: violinplot")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.violinplot(data=my_expenses_data)
plt.show()

print("#"*40, end="\n\n")
##############################


print("Graph-4: violinplot")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.violinplot(data=my_expenses_data, x="Month", y="Amount Spent")
plt.show()

print("#"*40, end="\n\n")
##############################

print("Graph-5: barplot")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.barplot(data=my_expenses_data, x="Month", y="Amount Spent")
plt.show()

print("#"*40, end="\n\n")
##############################


print("Graph-6: facetgrid")
print("-"*20)
# -----------------

import matplotlib.pyplot as plt

import seaborn as sns
myplot = sns.FacetGrid(data=my_expenses_data, col="Month")
myplot.map(plt.plot, "Amount Spent")
plt.show()

print("#"*40, end="\n\n")
##############################
