# -*- coding: utf-8 -*-
"""生成 Topic 03 notebook：DataFrames Continued 两个练习（识别缺失值 / 填充缺失值）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

# ============ 标题 ============
md("# CISC7204 BONUS Assignment 03\n"
   "# Topic 03: Using pandas methods to clean, transform, and summarize your data\n"
   "# Exercise 1 - Identifying missing values\n"
   "Student ID: mc65236")

# ============ Exercise 1 ============
md("## Use `pd.read_csv` to read `\"penguins.csv\"` into a dataframe variable named `penguins`")

code('''import pandas as pd

penguins = pd.read_csv("penguins.csv")
penguins''')

md("## Write the pandas code to count the number of missing values by column")

code('''penguins.isna().sum()''')

md("## Write the pandas code to get the proportion of missing values by row. Store this to a variable named `percent_missing_by_row`")

code('''percent_missing_by_row = penguins.isna().mean(axis=1)
percent_missing_by_row''')

md("## Sort the `percent_missing_by_row` series in descending order. How many of the rows are mostly empty?")

code('''percent_missing_by_row.sort_values(ascending=False)

# A row is "mostly empty" when more than half of its columns are missing
mostly_empty = (percent_missing_by_row > 0.5).sum()
print(f"Rows that are mostly empty: {mostly_empty}")''')

# ============ Exercise 2 ============
md("---\n"
   "# Exercise 2 - Filling missing values\n"
   "Student ID: mc65236")

md("## Run the cells above to remove or fill most of the missing values from the `df` variable")

code('''df = pd.DataFrame([
    {"item": "crackers",   "serving_size": "4 crackers", "calories": 10,   "fat": "1.1g", "sodium": "125mg", "price": 2.99},
    {"item": "club soda",  "serving_size": "8 oz",       "calories": None, "fat": None,   "sodium": "75mg",  "price": 2.25},
    {"item": "apple",      "serving_size": 2,            "calories": 95,   "fat": None,   "sodium": None,   "price": 1.99},
    {"item": "banana",     "serving_size": 3,            "calories": 105,  "fat": "0.4g", "sodium": "1mg",  "price": None},
    {"item": "spam",       "serving_size": "1 tin",      "calories": None, "fat": None,   "sodium": None,   "price": None},
])
df.set_index("item", inplace=True)

# Apples and club soda don't have fat, so these missing values can be 0
df.fat = df.fat.fillna(0)

# An average price might be reasonable here, since we don't have other information
df.loc[df.price.isna(), "price"] = df.price.mean()

# Actual Spam information
spam_calories = 1080
spam_fat = "96g"
spam_sodium = "4740mg"
spam_price = 3.25
df.loc[df.index == "spam", "calories":"price"] = [spam_calories, spam_fat, spam_sodium, spam_price]

df''')

md("## Fill the missing sodium value with a logical choice")

code('''# Apples contain no sodium, so a logical choice is "0mg"
df.loc["apple", "sodium"] = "0mg"
df''')

md("## Use `pd.read_csv` to read `\"penguins.csv\"` into a dataframe variable named `penguins`")

code('''penguins = pd.read_csv("penguins.csv")''')

md("## Fill the missing values of the `bill_length_mm` with its average")

code('''penguins["bill_length_mm"] = penguins["bill_length_mm"].fillna(penguins["bill_length_mm"].mean())
penguins["bill_length_mm"].isna().sum()''')

md("## Fill in the missing values for `bill_depth_mm` with its average")

code('''penguins["bill_depth_mm"] = penguins["bill_depth_mm"].fillna(penguins["bill_depth_mm"].mean())
penguins["bill_depth_mm"].isna().sum()''')

md("## Fill in the missing values for `body_mass_g` with its average")

code('''penguins["body_mass_g"] = penguins["body_mass_g"].fillna(penguins["body_mass_g"].mean())
penguins["body_mass_g"].isna().sum()''')

md("## Run `.value_counts` on the `sex` column")

code('''penguins["sex"].value_counts()''')

md("## Fill the missing values in the `sex` column with the `mode` (Follow .mode() with [0] to access the string value)")

code('''penguins["sex"] = penguins["sex"].fillna(penguins["sex"].mode()[0])
penguins["sex"].isna().sum()''')

md("## Run `.value_counts` on the `sex` column again, after filling the missing values")

code('''penguins["sex"].value_counts()''')

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\BONUS_Assignment03\Topic03\CISC7204-BonusAssgn-Topic03-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
