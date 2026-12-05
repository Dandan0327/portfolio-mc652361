# -*- coding: utf-8 -*-
"""生成 Topic 02 notebook：DataFrames 两个练习（构建 / 导入 CSV）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

# ============ 标题 ============
md("# CISC7204 BONUS Assignment 03\n"
   "# Topic 02: Introducing the pandas DataFrame\n"
   "# Exercise 1 - DataFrames: Renaming Columns\n"
   "Student ID: mc65236")

# ============ Exercise 1 ============
md("## Assign DataFrame named `items` out of the following list of dictionaries.")

code('''import pandas as pd

items = [
    {"item name": "USB cable", "price": "$10.99", "type": "USB C to USB C"},
    {"item name": "USB cable", "price": "$10.99", "type": "USB A to USB C"},
    {"item name": "Batteries", "price": "$9.99", "type": "AA"},
    {"item name": "Batteries", "price": "$8.99", "type": "AAA"},
    {"item name": "Mouse", "price": "$12.99", "type": "Wireless USB"},
]
items = pd.DataFrame(items)
items''')

md("## Rename the `item name` column to `item_name`")

code('''items.rename(columns={"item name": "item_name"}, inplace=True)
items''')

md("## Add a column named `units_sold` to this DataFrame and assign the values `[41, 113, 54, 35, 22]`")

code('''items["units_sold"] = [41, 113, 54, 35, 22]
items''')

md("## Convert the `price` column into a float (remove non-numeric characters)")

code('''items["price"] = items["price"].str.replace("$", "").astype(float)
items''')

md("## Create a new column named `total_revenue` that holds the `price` column times the `units_sold` column")

code('''items["total_revenue"] = items["price"] * items["units_sold"]
items''')

md("## Round the `total_revenue` column values to the nearest cent.")

code('''items["total_revenue"] = items["total_revenue"].round(2)
items''')

# ============ Exercise 2 ============
md("---\n"
   "# Exercise 2 - DataFrames: Importing a CSV dataset\n"
   "Student ID: mc65236")

md("## Use `pd.read_csv` to read `mpg.csv` into a dataframe variable named `mpg`")

code('''import pandas as pd

mpg = pd.read_csv("mpg.csv")
mpg''')

md("## Look at the `trans` column to understand how to detect automatic transmissions")

code('''mpg["trans"].head(10)''')

md("## Create a new column named `is_automatic` that holds a Boolean if that given vehicle is an automatic transmission or not.")

code('''mpg["is_automatic"] = mpg["trans"].str.startswith("auto")
mpg.head()''')

md("## Use the `is_automatic` column to sum up the number of automatic vehicles in this dataset.")

code('''automatic_count = mpg["is_automatic"].sum()
print(f"Number of automatic vehicles: {automatic_count}")''')

md("## Write the pandas code to determine what percentage of the vehicles are subcompacts?")

code('''subcompact_pct = (mpg["class"] == "subcompact").mean() * 100
print(f"Percentage of subcompact vehicles: {subcompact_pct:.2f}%")''')

md("## Create a `fuel_economy` column. Fuel economy is a weighted average of the city value by 55% and the highway value by 45%.")

code('''mpg["fuel_economy"] = mpg["cty"] * 0.55 + mpg["hwy"] * 0.45
mpg.head()''')

md("## Use Boolean masking to find all of the vehicles with a `fuel_economy` above the median `fuel_economy`.")

code('''median_fuel_economy = mpg["fuel_economy"].median()
print(f"Median fuel economy: {median_fuel_economy:.2f}")

above_median = mpg[mpg["fuel_economy"] > median_fuel_economy]
above_median.head()''')

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\BONUS_Assignment03\Topic02\CISC7204-BonusAssgn-Topic02-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
