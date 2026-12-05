# -*- coding: utf-8 -*-
"""生成 Topic 04 notebook：Pandas Aggregation 两个练习（crosstab/pivot_table + groupby）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

# ============ 标题 ============
md("# CISC7204 BONUS Assignment 03\n"
   "# Topic 04: Using group-by and aggregate functions on DataFrames\n"
   "# Exercise 1 - Aggregating (crosstab and pivot_table)\n"
   "Student ID: mc65236")

# ============ Exercise 1 ============
md("## Use crosstab on the `tips` dataframe to count the number of differently sized tables for each time of day. *Hint* remember that `.size` is a built-in attribute on pandas objects.")

code('''import pandas as pd

df = pd.read_csv("tips.csv")

# .size is a built-in attribute on pandas objects, so use df["size"] as the column
pd.crosstab(index=df.time, columns=df["size"])''')

md("## Use `pd.read_csv` and the `mpg.csv` file to create a dataframe named `mpg`.")

code('''mpg = pd.read_csv("mpg.csv")
mpg''')

md("## Use `.crosstab` to count the number of vehicles for each combination of class and drivetrain. *Hint* remember that `class` is a reserved word in Python.")

code('''# "class" is a reserved word in Python, so use mpg["class"] instead of mpg.class
pd.crosstab(index=mpg["class"], columns=mpg.drv)''')

md("## Use `.crosstab` to count the number of vehicles for each combination of manufacturer and drivetrain.")

code('''pd.crosstab(index=mpg.manufacturer, columns=mpg.drv)''')

md("## Use `.pivot_table` and `mpg` to calculate the average highway mileage for each combination of vehicle class and drivetrain.")

code('''pd.pivot_table(mpg, values="hwy", index="class", columns="drv")''')

md("## Use `.pivot_table` and `mpg` to calculate the median city mileage for each combination of manufacturer and drivetrain.")

code('''pd.pivot_table(mpg, values="cty", aggfunc="median", index="manufacturer", columns="drv")''')

# ============ Exercise 2 ============
md("---\n"
   "# Exercise 2 - Aggregating (groupby)\n"
   "Student ID: mc65236")

md("## Use the `\"mpg.csv\"` dataset to create a dataframe named `mpg`")

code('''mpg = pd.read_csv("mpg.csv")''')

md("## Group by manufacturer and obtain the highest hwy mileage for each manufacturer")

code('''mpg.groupby("manufacturer").hwy.max()''')

md("## Group by the manufacturer and obtain the average hwy and cty mileage")

code('''mpg.groupby("manufacturer")[["hwy", "cty"]].mean()''')

md("## Group by the number of cylinders and get the average displacement for each cylinder")

code('''mpg.groupby("cyl").displ.mean()''')

md("## Group by the vehicle class, then calculate the average and standard deviation of hwy mileage")

code('''mpg.groupby("class").hwy.agg(["mean", "std"])''')

md("## Which vehicle class has the largest standard deviation of hwy mileage?")

code('''class_std = mpg.groupby("class").hwy.std()
class_std.idxmax()''')

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\BONUS_Assignment03\Topic04\CISC7204-BonusAssgn-Topic04-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
