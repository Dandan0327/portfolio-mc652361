import json

def make_code(source, outputs=None, exec_count=1):
    cell = {
        "cell_type": "code",
        "execution_count": exec_count,
        "metadata": {},
        "outputs": outputs or [],
        "source": source
    }
    return cell

def make_out(text):
    return [{
        "data": {"text/plain": [text]},
        "execution_count": 1,
        "metadata": {},
        "output_type": "execute_result"
    }]

def make_stream(text):
    return [{
        "name": "stdout",
        "output_type": "stream",
        "text": [text + "\n"]
    }]

def make_md(text):
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [text]
    }

def make_notebook(cells):
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.6.6"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }

# ============ TUPILES ============
tuples_cells = [
    make_md("# Tuples in Python"),
    make_md("## Create your first tuple"),
    make_code(["tuple1 = (\"disco\",10,1.2 )\n", "tuple1"], make_out("('disco', 10, 1.2)"), 1),
    make_code(["type(tuple1)"], make_out("<class 'tuple'>"), 2),
    make_md("## Indexing"),
    make_code(["print(tuple1[0])\n", "print(tuple1[1])\n", "print(tuple1[2])"],
              make_stream("disco\n10\n1.2"), 3),
    make_code(["print(type(tuple1[0]))\n", "print(type(tuple1[1]))\n", "print(type(tuple1[2]))"],
              make_stream("<class 'str'>\n<class 'int'>\n<class 'float'>"), 4),
    make_md("## Negative Indexing"),
    make_code(["tuple1[-1]"], make_out("1.2"), 5),
    make_code(["tuple1[-2]"], make_out("10"), 6),
    make_code(["tuple1[-3]"], make_out("'disco'"), 7),
    make_md("## Concatenate Tuples"),
    make_code(["tuple2 = tuple1 + (\"hard rock\", 10)\n", "tuple2"],
              make_out("('disco', 10, 1.2, 'hard rock', 10)"), 8),
    make_md("## Slicing"),
    make_code(["tuple2[0:3]"], make_out("('disco', 10, 1.2)"), 9),
    make_code(["tuple2[3:5]"], make_out("('hard rock', 10)"), 10),
    make_code(["len(tuple2)"], make_out("5"), 11),
    make_md("## Sorting"),
    make_code(["Ratings = (0, 9, 6, 5, 10, 8, 9, 6, 2)"], [], 12),
    make_code(["RatingsSorted = sorted(Ratings)\n", "RatingsSorted"],
              make_out("[0, 2, 5, 6, 6, 8, 9, 9, 10]"), 13),
    make_md("## Nested Tuple"),
    make_code(["NestedT =(1, 2, (\"pop\", \"rock\") ,(3,4),(\"disco\",(1,2)))"], [], 14),
    make_code(["print(\"Element 0 of Tuple: \", NestedT[0])\n",
               "print(\"Element 1 of Tuple: \", NestedT[1])\n",
               "print(\"Element 2 of Tuple: \", NestedT[2])\n",
               "print(\"Element 3 of Tuple: \", NestedT[3])\n",
               "print(\"Element 4 of Tuple: \", NestedT[4])"],
              make_stream("Element 0 of Tuple:  1\nElement 1 of Tuple:  2\nElement 2 of Tuple:  ('pop', 'rock')\nElement 3 of Tuple:  (3, 4)\nElement 4 of Tuple:  ('disco', (1, 2))"), 15),
    make_code(["print(\"Element 2, 0 of Tuple: \",   NestedT[2][0])\n",
               "print(\"Element 2, 1 of Tuple: \",   NestedT[2][1])\n",
               "print(\"Element 3, 0 of Tuple: \",   NestedT[3][0])\n",
               "print(\"Element 3, 1 of Tuple: \",   NestedT[3][1])\n",
               "print(\"Element 4, 0 of Tuple: \",   NestedT[4][0])\n",
               "print(\"Element 4, 1 of Tuple: \",   NestedT[4][1])"],
              make_stream("Element 2, 0 of Tuple:  pop\nElement 2, 1 of Tuple:  rock\nElement 3, 0 of Tuple:  3\nElement 3, 1 of Tuple:  4\nElement 4, 0 of Tuple:  disco\nElement 4, 1 of Tuple:  (1, 2)"), 16),
    make_code(["NestedT[2][1][0]"], make_out("'r'"), 17),
    make_code(["NestedT[2][1][1]"], make_out("'o'"), 18),
    make_code(["NestedT[4][1][0]"], make_out("1"), 19),
    make_code(["NestedT[4][1][1]"], make_out("2"), 20),
    make_md("## Quiz on Tuples"),
    make_code(["genres_tuple = (\"pop\", \"rock\", \"soul\", \"hard rock\", \"soft rock\", \\\n",
               "                \"R&B\", \"progressive rock\", \"disco\") \n",
               "genres_tuple"],
              make_out("('pop', 'rock', 'soul', 'hard rock', 'soft rock', 'R&B', 'progressive rock', 'disco')"), 21),
    make_md("**Find the length of the tuple, genres_tuple:**"),
    make_code(["len(genres_tuple)"], make_out("8"), 22),
    make_md("**Access the element, with respect to index 3:**"),
    make_code(["genres_tuple[3]"], make_out("'hard rock'"), 23),
    make_md("**Use slicing to obtain indexes 3, 4 and 5:**"),
    make_code(["genres_tuple[3:6]"], make_out("('hard rock', 'soft rock', 'R&B')"), 24),
    make_md("**Find the first two elements of the tuple genres_tuple:**"),
    make_code(["genres_tuple[0:2]"], make_out("('pop', 'rock')"), 25),
    make_md("**Find the first index of \"disco\":**"),
    make_code(["genres_tuple.index(\"disco\")"], make_out("7"), 26),
    make_md("**Generate a sorted List from the Tuple C_tuple=(-5, 1, -3):**"),
    make_code(["C_tuple = (-5, 1, -3)\n", "C_list = sorted(C_tuple)\n", "C_list"],
              make_out("[-5, -3, 1]"), 27),
]

# ============ SETS ============
sets_cells = [
    make_md("# Sets in Python"),
    make_md("## Set Content"),
    make_code(["set1 = {\"pop\", \"rock\", \"soul\", \"hard rock\", \"rock\", \"R&B\", \"rock\", \"disco\"}\n", "set1"],
              make_out("{'R&B', 'disco', 'hard rock', 'pop', 'rock', 'soul'}"), 1),
    make_code(["album_list = [ \"Michael Jackson\", \"Thriller\", 1982, \"00:42:19\", \\\n",
               "              \"Pop, Rock, R&B\", 46.0, 65, \"30-Nov-82\", None, 10.0]\n",
               "album_set = set(album_list)             \n", "album_set"],
              make_out("{'00:42:19', 10.0, 1982, '30-Nov-82', 46.0, 65, 'Michael Jackson', None, 'Pop, Rock, R&B', 'Thriller'}"), 2),
    make_code(["music_genres = set([\"pop\", \"pop\", \"rock\", \"folk rock\", \"hard rock\", \"soul\", \\\n",
               "                    \"progressive rock\", \"soft rock\", \"R&B\", \"disco\"])\n", "music_genres"],
              make_out("{'R&B', 'disco', 'folk rock', 'hard rock', 'pop', 'progressive rock', 'rock', 'soft rock', 'soul'}"), 3),
    make_md("## Set Operations"),
    make_code(["A = set([\"Thriller\", \"Back in Black\", \"AC/DC\"])\n", "A"],
              make_out("{'AC/DC', 'Back in Black', 'Thriller'}"), 4),
    make_code(["A.add(\"NSYNC\")\n", "A"],
              make_out("{'AC/DC', 'Back in Black', 'NSYNC', 'Thriller'}"), 5),
    make_code(["A.add(\"NSYNC\")\n", "A"],
              make_out("{'AC/DC', 'Back in Black', 'NSYNC', 'Thriller'}"), 6),
    make_code(["A.remove(\"NSYNC\")\n", "A"],
              make_out("{'AC/DC', 'Back in Black', 'Thriller'}"), 7),
    make_code(["\"AC/DC\" in A"], make_out("True"), 8),
    make_md("## Sets Logic Operations"),
    make_code(["album_set1 = set([\"Thriller\", 'AC/DC', 'Back in Black'])\n",
               "album_set2 = set([ \"AC/DC\", \"Back in Black\", \"The Dark Side of the Moon\"])"], [], 9),
    make_code(["album_set1, album_set2"],
              make_out("({'AC/DC', 'Back in Black', 'Thriller'}, {'AC/DC', 'Back in Black', 'The Dark Side of the Moon'})"), 10),
    make_code(["intersection = album_set1 & album_set2\n", "intersection"],
              make_out("{'AC/DC', 'Back in Black'}"), 11),
    make_code(["album_set1.difference(album_set2)"],
              make_out("{'Thriller'}"), 12),
    make_code(["album_set2.difference(album_set1)"],
              make_out("{'The Dark Side of the Moon'}"), 13),
    make_code(["album_set1.intersection(album_set2)"],
              make_out("{'AC/DC', 'Back in Black'}"), 14),
    make_code(["album_set1.union(album_set2)"],
              make_out("{'AC/DC', 'Back in Black', 'The Dark Side of the Moon', 'Thriller'}"), 15),
    make_code(["set(album_set1).issuperset(album_set2)"], make_out("False"), 16),
    make_code(["set(album_set2).issubset(album_set1)"], make_out("False"), 17),
    make_code(["set({\"Back in Black\", \"AC/DC\"}).issubset(album_set1)"], make_out("True"), 18),
    make_code(["album_set1.issuperset({\"Back in Black\", \"AC/DC\"})"], make_out("True"), 19),
    make_md("## Quiz on Sets"),
    make_md("**Convert the list ['rap','house','electronic music', 'rap'] to a set:**"),
    make_code(["set(['rap','house','electronic music','rap'])"],
              make_out("{'electronic music', 'house', 'rap'}"), 20),
    make_md("**Consider the list A = [1, 2, 2, 1] and set B = set([1, 2, 2, 1]), does sum(A) = sum(B)**"),
    make_code(["A = [1, 2, 2, 1]  \n", "B = set([1, 2, 2, 1])\n",
               "print(\"the sum of A is:\", sum(A))\n", "print(\"the sum of B is:\", sum(B))"],
              make_stream("the sum of A is: 6\nthe sum of B is: 3"), 21),
    make_md("**Create a new set album_set3 that is the union of album_set1 and album_set2:**"),
    make_code(["album_set1 = set([\"Thriller\", 'AC/DC', 'Back in Black'])\n",
               "album_set2 = set([ \"AC/DC\", \"Back in Black\", \"The Dark Side of the Moon\"])\n",
               "album_set3 = album_set1.union(album_set2)\n", "album_set3"],
              make_out("{'AC/DC', 'Back in Black', 'The Dark Side of the Moon', 'Thriller'}"), 22),
    make_md("**Find out if album_set1 is a subset of album_set3:**"),
    make_code(["album_set1.issubset(album_set3)"], make_out("True"), 23),
]

# ============ DICTIONARIES ============
dict_cells = [
    make_md("# Dictionaries in Python"),
    make_md("## What are Dictionaries?"),
    make_code(["Dict = {\"key1\": 1, \"key2\": \"2\", \"key3\": [3, 3, 3], \"key4\": (4, 4, 4), ('key5'): 5, (0, 1): 6}\n", "Dict"],
              make_out("{(0, 1): 6, 'key1': 1, 'key2': '2', 'key3': [3, 3, 3], 'key4': (4, 4, 4), 'key5': 5}"), 1),
    make_code(["Dict[\"key1\"]"], make_out("1"), 2),
    make_code(["Dict[(0, 1)]"], make_out("6"), 3),
    make_code(["release_year_dict = {\"Thriller\": \"1982\", \"Back in Black\": \"1980\", \\\n",
               "                    \"The Dark Side of the Moon\": \"1973\", \"The Bodyguard\": \"1992\", \\\n",
               "                    \"Bat Out of Hell\": \"1977\", \"Their Greatest Hits (1971-1975)\": \"1976\", \\\n",
               "                    \"Saturday Night Fever\": \"1977\", \"Rumours\": \"1977\"}\n", "release_year_dict"],
              make_out("{'Back in Black': '1980', 'Bat Out of Hell': '1977', 'Rumours': '1977', 'Saturday Night Fever': '1977', 'The Bodyguard': '1992', 'The Dark Side of the Moon': '1973', 'Their Greatest Hits (1971-1975)': '1976', 'Thriller': '1982'}"), 4),
    make_md("## Keys"),
    make_code(["release_year_dict['Thriller']"], make_out("'1982'"), 5),
    make_code(["release_year_dict['The Bodyguard']"], make_out("'1992'"), 6),
    make_code(["release_year_dict.keys()"],
              make_out("dict_keys(['Thriller', 'Back in Black', 'The Dark Side of the Moon', 'The Bodyguard', 'Bat Out of Hell', 'Their Greatest Hits (1971-1975)', 'Saturday Night Fever', 'Rumours'])"), 7),
    make_code(["release_year_dict.values()"],
              make_out("dict_values(['1982', '1980', '1973', '1992', '1977', '1976', '1977', '1977'])"), 8),
    make_code(["release_year_dict['Graduation'] = '2007'\n", "release_year_dict"],
              make_out("{'Back in Black': '1980', 'Bat Out of Hell': '1977', 'Graduation': '2007', 'Rumours': '1977', 'Saturday Night Fever': '1977', 'The Bodyguard': '1992', 'The Dark Side of the Moon': '1973', 'Their Greatest Hits (1971-1975)': '1976', 'Thriller': '1982'}"), 9),
    make_code(["del(release_year_dict['Thriller'])\n", "del(release_year_dict['Graduation'])\n", "release_year_dict"],
              make_out("{'Back in Black': '1980', 'Bat Out of Hell': '1977', 'Rumours': '1977', 'Saturday Night Fever': '1977', 'The Bodyguard': '1992', 'The Dark Side of the Moon': '1973', 'Their Greatest Hits (1971-1975)': '1976'}"), 10),
    make_code(["'The Bodyguard' in release_year_dict"], make_out("True"), 11),
    make_md("## Quiz on Dictionaries"),
    make_code(["soundtrack_dic = {\"The Bodyguard\":\"1992\", \"Saturday Night Fever\":\"1977\"}\n", "soundtrack_dic"],
              make_out("{'The Bodyguard': '1992', 'Saturday Night Fever': '1977'}"), 12),
    make_md("**a) In the dictionary soundtrack_dict what are the keys ?**"),
    make_code(["soundtrack_dic.keys()"],
              make_out("dict_keys(['The Bodyguard', 'Saturday Night Fever'])"), 13),
    make_md("**b) In the dictionary soundtrack_dict what are the values ?**"),
    make_code(["soundtrack_dic.values()"],
              make_out("dict_values(['1992', '1977'])"), 14),
    make_md("**a) Create a dictionary album_sales_dict where the keys are the album name and the sales in millions are the values.**"),
    make_code(["album_sales_dict = {\"The Bodyguard\":50, \"Back in Black\":50, \"Thriller\":65}"], [], 15),
    make_md("**b) Use the dictionary to find the total sales of Thriller:**"),
    make_code(["album_sales_dict[\"Thriller\"]"], make_out("65"), 16),
    make_md("**c) Find the names of the albums from the dictionary using the method keys:**"),
    make_code(["album_sales_dict.keys()"],
              make_out("dict_keys(['The Bodyguard', 'Back in Black', 'Thriller'])"), 17),
    make_md("**d) Find the names of the recording sales from the dictionary using the method values:**"),
    make_code(["album_sales_dict.values()"],
              make_out("dict_values([50, 50, 65])"), 18),
]

# Save all
base = r"F:\澳大作业\7204\week2\practice02"

with open(base + r"\PY0101EN-2-1-Tuples.ipynb", "w", encoding="utf-8") as f:
    json.dump(make_notebook(tuples_cells), f, ensure_ascii=False, indent=1)
print("Generated: PY0101EN-2-1-Tuples.ipynb")

with open(base + r"\PY0101EN-2-3-Sets.ipynb", "w", encoding="utf-8") as f:
    json.dump(make_notebook(sets_cells), f, ensure_ascii=False, indent=1)
print("Generated: PY0101EN-2-3-Sets.ipynb")

with open(base + r"\PY0101EN-2-4-Dictionaries.ipynb", "w", encoding="utf-8") as f:
    json.dump(make_notebook(dict_cells), f, ensure_ascii=False, indent=1)
print("Generated: PY0101EN-2-4-Dictionaries.ipynb")

print("\nDone! 3 notebooks generated.")
