# -*- coding: utf-8 -*-
"""生成 CISC7204-BonusAssgn-Topic01-mc65236.ipynb（Topic 01 三个练习）"""
import json, os

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text}

def code(src):
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": src}

cells = []

# ============ Exercise 1 ============
cells.append(md("# CISC7204 BONUS Assignment 03\n# Topic 01: Starting with pandas Series\n# Exercise 1 - Panda Series\nStudent ID: mc65236"))
cells.append(md("## Exercise 1: Create a series named `a` that is the numbers [1, 2, 3, 4, 5]"))
cells.append(code("import pandas as pd\n\na = pd.Series([1, 2, 3, 4, 5])\na"))
cells.append(md("## Create a series named `b` that is the numbers [1, 1, 2, 3, 5]"))
cells.append(code("b = pd.Series([1, 1, 2, 3, 5])\nb"))
cells.append(md("## Square `a` and reassign to the variable `a`"))
cells.append(code("a = a ** 2\na"))
cells.append(md("## Square `b` and reassign to the variable `b`"))
cells.append(code("b = b ** 2\nb"))
cells.append(md("## Add the squares `a` and `b`. Assign to a variable named `sum_of_squares`"))
cells.append(code("sum_of_squares = a + b\nsum_of_squares"))
cells.append(md("## Take the square root of that sum (raising to the 0.5 power)"))
cells.append(code("sum_of_squares ** 0.5"))

# ============ Exercise 2 ============
cells.append(md("---\n# Exercise 2 - pandas series: Filtering series"))
cells.append(md("## Make a series of values [-4, -3, -2, -1, 0, 1, 2, 3, 4] and store to a variable named `ser`"))
cells.append(code("ser = pd.Series([-4, -3, -2, -1, 0, 1, 2, 3, 4])\nser"))
cells.append(md("## Filter out only the number 2"))
cells.append(code("ser[ser != 2]"))
cells.append(md("## Filter out the number 2 or 4"))
cells.append(code("ser[~ser.isin([2, 4])]"))
cells.append(md("## Create `is_positive` Boolean series, then `positives` with only positive numbers"))
cells.append(code("is_positive = ser > 0\npositives = ser[is_positive]\npositives"))
cells.append(md("## Create `is_even` Boolean series and `evens` with only even numbers"))
cells.append(code("is_even = ser % 2 == 0\nevens = ser[is_even]\nevens"))
cells.append(md("## Produce `is_even_and_positive` and `even_positives` (even and positive numbers)"))
cells.append(code("is_even_and_positive = (ser % 2 == 0) & (ser > 0)\neven_positives = ser[is_even_and_positive]\neven_positives"))
cells.append(md("## Produce `is_even_or_positive` using | for OR, and `even_or_positive`"))
cells.append(code("is_even_or_positive = (ser % 2 == 0) | (ser > 0)\neven_or_positive = ser[is_even_or_positive]\neven_or_positive"))
cells.append(md("## Use `.loc` to reassign all numbers that are both even and positive to be the number zero"))
cells.append(code("ser_updated = ser.copy()\nser_updated.loc[is_even_and_positive] = 0\nser_updated"))

# ============ Exercise 3 ============
cells.append(md("---\n# Exercise 3 - pandas series: Strings"))
cells.append(md("## Create a series named `vegetables` from the list of strings"))
cells.append(code('''vegetables = pd.Series(["Onion", "cucumber", "Carrot", "squash", "Potato", "Asparagus", "kale", "Broccoli", "spinach"])
vegetables'''))
cells.append(md("## Lowercase all of the vegetables and reassign"))
cells.append(code("vegetables = vegetables.str.lower()\nvegetables"))
cells.append(md("## Sort the strings in alphabetical order"))
cells.append(code("vegetables = vegetables.sort_values()\nvegetables"))
cells.append(md("## Show only the vegetables that start with a vowel"))
cells.append(code("vegetables[vegetables.str[0].isin(['a', 'e', 'i', 'o', 'u'])]"))
cells.append(md("## Show the vegetables that have exactly two vowels"))
cells.append(code("vegetables[vegetables.str.count('[aeiou]') == 2]"))
cells.append(md("## Make a new series named `prices` holding [\"$2.99\", \"$1,200.25\", \"$5.99\", \"$2,350.00\"]"))
cells.append(code('''prices = pd.Series(["$2.99", "$1,200.25", "$5.99", "$2,350.00"])
prices'''))
cells.append(md("## Reassign `prices` to hold only a string of numbers (remove $ and ,)"))
cells.append(code("prices = prices.str.replace('$', '').str.replace(',', '')\nprices"))
cells.append(md("## Reassign `prices` to be a float data type"))
cells.append(code("prices = prices.astype(float)\nprices"))
cells.append(md("## Multiply the `prices` series by 0.9"))
cells.append(code("prices * 0.9"))

nb = {"cells": cells, "metadata": {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"}
}, "nbformat": 4, "nbformat_minor": 5}

out = r"F:\澳大作业\7204\BONUS_Assignment03\Topic01\CISC7204-BonusAssgn-Topic01-mc65236.ipynb"
with open(out, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print("written:", out, os.path.getsize(out), "bytes,", len(cells), "cells")
