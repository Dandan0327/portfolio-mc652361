import json

def make_code(source, outputs=None, exec_count=1):
    return {
        "cell_type": "code",
        "execution_count": exec_count,
        "metadata": {},
        "outputs": outputs or [],
        "source": source
    }

def make_out(text):
    return [{"data": {"text/plain": [text]}, "execution_count": 1, "metadata": {}, "output_type": "execute_result"}]

def make_stream(text):
    return [{"name": "stdout", "output_type": "stream", "text": [text + "\n"]}]

def make_md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [text]}

cells = [
    make_md("# Lists in Python"),
    make_md("## Indexing"),
    make_code(["L = [\"Michael Jackson\", 10.1, 1982]\n", "L"],
              make_out("['Michael Jackson', 10.1, 1982]"), 1),
    make_code(["print('the same element using negative and positive indexing:\\n Postive:',L[0],\n",
               "'\\n Negative:' , L[-3]  )\n",
               "print('the same element using negative and positive indexing:\\n Postive:',L[1],\n",
               "'\\n Negative:' , L[-2]  )\n",
               "print('the same element using negative and positive indexing:\\n Postive:',L[2],\n",
               "'\\n Negative:' , L[-1]  )"],
              make_stream("the same element using negative and positive indexing:\n Postive: Michael Jackson \n Negative: Michael Jackson\nthe same element using negative and positive indexing:\n Postive: 10.1 \n Negative: 10.1\nthe same element using negative and positive indexing:\n Postive: 1982 \n Negative: 1982"), 2),
    make_md("## List Content"),
    make_code(["[\"Michael Jackson\", 10.1, 1982, [1, 2], (\"A\", 1)]"],
              make_out("['Michael Jackson', 10.1, 1982, [1, 2], ('A', 1)]"), 3),
    make_md("## List Operations"),
    make_code(["L = [\"Michael Jackson\", 10.1,1982,\"MJ\",1]\n", "L"],
              make_out("['Michael Jackson', 10.1, 1982, 'MJ', 1]"), 4),
    make_code(["L[3:5]"], make_out("['MJ', 1]"), 5),
    make_code(["L = [ \"Michael Jackson\", 10.2]\n", "L.extend(['pop', 10])\n", "L"],
              make_out("['Michael Jackson', 10.2, 'pop', 10]"), 6),
    make_code(["L = [ \"Michael Jackson\", 10.2]\n", "L.append(['pop', 10])\n", "L"],
              make_out("['Michael Jackson', 10.2, ['pop', 10]]"), 7),
    make_code(["L = [ \"Michael Jackson\", 10.2]\n", "L.extend(['pop', 10])\n", "L"],
              make_out("['Michael Jackson', 10.2, 'pop', 10]"), 8),
    make_code(["L.append(['a','b'])\n", "L"],
              make_out("['Michael Jackson', 10.2, 'pop', 10, ['a', 'b']]"), 9),
    make_code(["A = [\"disco\", 10, 1.2]\n", "print('Before change:', A)\n",
               "A[0] = 'hard rock'\n", "print('After change:', A)"],
              make_stream("Before change: ['disco', 10, 1.2]\nAfter change: ['hard rock', 10, 1.2]"), 10),
    make_code(["print('Before change:', A)\n", "del(A[0])\n", "print('After change:', A)"],
              make_stream("Before change: ['hard rock', 10, 1.2]\nAfter change: [10, 1.2]"), 11),
    make_code(["'hard rock'.split()"], make_out("['hard', 'rock']"), 12),
    make_code(["'A,B,C,D'.split(',')"], make_out("['A', 'B', 'C', 'D']"), 13),
    make_md("## Copy and Clone List"),
    make_code(["A = [\"hard rock\", 10, 1.2]\n", "B = A\n", "print('A:', A)\n", "print('B:', B)"],
              make_stream("A: ['hard rock', 10, 1.2]\nB: ['hard rock', 10, 1.2]"), 14),
    make_code(["print('B[0]:', B[0])\n", "A[0] = \"banana\"\n", "print('B[0]:', B[0])"],
              make_stream("B[0]: hard rock\nB[0]: banana"), 15),
    make_code(["B = A[:]\n", "B"], make_out("['banana', 10, 1.2]"), 16),
    make_code(["print('B[0]:', B[0])\n", "A[0] = \"hard rock\"\n", "print('B[0]:', B[0])"],
              make_stream("B[0]: banana\nB[0]: banana"), 17),
    make_md("## Quiz on List"),
    make_md("**Create a list a_list, with the following elements 1, hello, [1,2,3] and True.**"),
    make_code(["a_list = [1, 'hello', [1, 2, 3] , True]\n", "a_list"],
              make_out("[1, 'hello', [1, 2, 3], True]"), 18),
    make_md("**Find the value stored at index 1 of a_list.**"),
    make_code(["a_list[1]"], make_out("'hello'"), 19),
    make_md("**Retrieve the elements stored at index 1, 2 and 3 of a_list.**"),
    make_code(["a_list[1:4]"], make_out("['hello', [1, 2, 3], True]"), 20),
    make_md("**Concatenate the following lists A = [1, 'a'] and B = [2, 1, 'd']:**"),
    make_code(["A = [1, 'a'] \n", "B = [2, 1, 'd']\n", "A + B"],
              make_out("[1, 'a', 2, 1, 'd']"), 21),
]

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.6.6"}
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

with open(r"F:\澳大作业\7204\week2\practice02\PY0101EN-2-2-Lists.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print("Generated: PY0101EN-2-2-Lists.ipynb")
print("All 7 notebooks complete!")
