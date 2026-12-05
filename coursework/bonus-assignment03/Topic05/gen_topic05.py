# -*- coding: utf-8 -*-
"""生成 Topic 05 notebook：Combining DataFrames（concat + merge joins）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

# ============ 标题 ============
md("# CISC7204 BONUS Assignment 03\n"
   "# Topic 05: Combining DataFrames, more on reading files, and writing DataFrames\n"
   "# Exercise 1 - Combining DataFrames (concat and merge)\n"
   "Student ID: mc65236")

md("## Read `\"2020_sales.csv\"`, `\"2021_sales.csv\"`, and `\"2022_sales.csv\"` into dataframes, then concatenate these 3 dataframes vertically.")

code('''import pandas as pd

sales_2020 = pd.read_csv("2020_sales.csv")
sales_2021 = pd.read_csv("2021_sales.csv")
sales_2022 = pd.read_csv("2022_sales.csv")

pd.concat([sales_2020, sales_2021, sales_2022])''')

md("## Create a `posts` dataframe of the following information.")

code('''posts = pd.DataFrame([
    {
        "author_id": 1,
        "title": "How I Learned Python"
    },
    {
        "author_id": 2,
        "title": "How I Learned to Stop Worrying and Love Pandas"
    },
    {
        "author_id": 2,
        "title": "Quick Tutorial on Installing Anaconda"
    },
    {
        "author_id": 9,
        "title": "Learning Pandas If You Already Work With Spreadsheets"
    }
])

posts''')

md("## The `users` dataframe (from the teaching section) will be used for the joins below.")

code('''users = pd.DataFrame({
    "user_id": [1, 2, 3, 4, 5, 6],
    "name": ["bob", "mary", "sally", "adam", "jane", "mike"],
    "role_id": [1, 2, 3, 3, None, None]
})

users''')

md("## Perform an inner join of `users` and `posts`. *Hint* Think about what data these two dataframes share in common.")

code('''# users.user_id and posts.author_id are the columns in common
users.merge(posts, left_on="user_id", right_on="author_id")''')

md("## Start with `users` then left join the `posts` dataframe.")

code('''users.merge(posts, left_on="user_id", right_on="author_id", how="left")''')

md("## Start with `users` then right join the `posts` dataframe.")

code('''users.merge(posts, left_on="user_id", right_on="author_id", how="right")''')

md("## Finally, perform an outer join of `users` and `posts`.")

code('''users.merge(posts, left_on="user_id", right_on="author_id", how="outer")''')

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\BONUS_Assignment03\Topic05\CISC7204-BonusAssgn-Topic05-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
