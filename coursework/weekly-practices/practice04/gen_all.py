import json
import os

def mc(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [text]}

def cc(source, outputs=None, count=1):
    return {"cell_type": "code", "execution_count": count, "metadata": {},
            "outputs": outputs or [], "source": source}

def out(text):
    return [{"data": {"text/plain": [text]}, "execution_count": 1, "metadata": {}, "output_type": "execute_result"}]

def stream(text):
    return [{"name": "stdout", "output_type": "stream", "text": [text + "\n"]}]

def nb(cells):
    return {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.6.6"}}, "nbformat": 4, "nbformat_minor": 2}

base = r"F:\澳大作业\7204\week2\practice04"

# Create example text file for ReadFile
example_content = "This is line 1\nThis is line 2\nThis is line 3\n"
with open(base + r"\Example1.txt", "w", encoding="utf-8") as f:
    f.write(example_content)
print("Example1.txt created")

# ============ 4.3 Pandas Quiz (Loading data) ============
c = [
    mc("<h3> Get to Know a numpy Array </h3>"),
    mc("You will use the dataframe <code>df</code> for the following:"),
    cc(["import pandas as pd\n", "\n", "df=pd.DataFrame({'a':[11,21,31],'b':[21,22,23]})\n"], [], 1),
    mc("1) plot the first three rows:"),
    cc(["df.head(3)"], out("    a   b\n0  11  21\n1  21  22\n2  31  23"), 2),
    mc("2) obtain column  <code> 'a' </code>"),
    cc(["df['a']"], out("0    11\n1    21\n2    31\nName: a, dtype: int64"), 3),
]
with open(base + r"\4.3_notebook_quizz_pandas.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("4.3 done")

# ============ 4.4 Pandas Quiz (Working with data) ============
c = [
    mc("<h3> Get to Know a Pandas Array </h3>"),
    mc("You will use the dataframe <code>df</code> for the following:"),
    cc(["import pandas as pd\n", "\n", "df=pd.DataFrame({'a':[1,2,1],'b':[1,1,1]})"], [], 1),
    mc("1) find the unique values in column <code> 'a' </code>:"),
    cc(["df['a'].unique()"], out("array([1, 2], dtype=int64)"), 2),
    mc("2) return a dataframe with only the rows where column <code> a </code> is less than two"),
    cc(["df[df['a'] < 2]"], out("   a  b\n0  1  1\n2  1  1"), 3),
]
with open(base + r"\4.4_notebook_quizz_pandas.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("4.4 done")

# ============ PY0101EN-4-1-ReadFile ============
c = [
    mc("# Reading Files Python"),
    mc("## Download Data"),
    cc(["# Download Example file\n", "\n", "# Example1.txt is already in the folder"], [], 1),
    mc("## Reading Text Files"),
    mc("We read the file:"),
    cc(["# Read the Example1.txt\n", "\n", 'example1 = "Example1.txt"\n', 'file1 = open(example1, "r")'], [], 2),
    mc("The name of the file:"),
    cc(["# Print the path of file\n", "\n", "file1.name"], out("'Example1.txt'"), 3),
    mc("The mode the file object is in:"),
    cc(["# Print the mode of file, either 'r' or 'w'\n", "\n", "file1.mode"], out("'r'"), 4),
    mc("We can read the file and assign it to a variable:"),
    cc(["# Read the file\n", "\n", "FileContent = file1.read()\n", "FileContent"],
       out("'This is line 1\\nThis is line 2\\nThis is line 3\\n'"), 5),
    mc("We can print the file:"),
    cc(["# Print the file with '\\n' as a new line\n", "\n", "print(FileContent)"],
       stream("This is line 1\nThis is line 2\nThis is line 3"), 6),
    mc("The file is of type string:"),
    cc(["# Type of file content\n", "\n", "type(FileContent)"], out("<class 'str'>"), 7),
    mc("We must close the file object:"),
    cc(["# Close file after finish\n", "\n", "file1.close()"], [], 8),
    mc("## A Better Way to Open a File"),
    cc(["# Open file using with\n", "\n", 'with open(example1, "r") as file1:\n', "    FileContent = file1.read()\n", "    print(FileContent)"],
       stream("This is line 1\nThis is line 2\nThis is line 3"), 9),
    mc("The file object is closed:"),
    cc(["# Verify if the file is closed\n", "\n", "file1.closed"], out("True"), 10),
    mc("We can see the info in the file:"),
    cc(["# See the content of file\n", "\n", "print(FileContent)"],
       stream("This is line 1\nThis is line 2\nThis is line 3"), 11),
    mc("We don't have to read the entire file, read the first 4 characters:"),
    cc(["# Read first four characters\n", "\n", 'with open(example1, "r") as file1:\n', "    print(file1.read(4))"],
       stream("This"), 12),
    mc("Read certain amount of characters:"),
    cc(["# Read certain amount of characters\n", "\n", 'with open(example1, "r") as file1:\n', "    print(file1.read(4))\n", "    print(file1.read(4))\n", "    print(file1.read(7))\n", "    print(file1.read(15))"],
       stream("This\n is \nline 1\n\nThis is line 2\n\nThis is line 3"), 13),
    mc("Read certain amount of characters (different):"),
    cc(["# Read certain amount of characters\n", "\n", 'with open(example1, "r") as file1:\n', "    print(file1.read(16))\n", "    print(file1.read(5))\n", "    print(file1.read(9))"],
       stream("This is line 1\n\nThis\n is line\n 2\nThis is"), 14),
    mc("We can also read one line of the file at a time:"),
    cc(["# Read one line\n", "\n", 'with open(example1, "r") as file1:\n', '    print("first line: " + file1.readline())'],
       stream("first line: This is line 1"), 15),
    mc("We can use a loop to iterate through each line:"),
    cc(["# Iterate through the lines\n", "\n", 'with open(example1,"r") as file1:\n', "        i = 0;\n", "        for line in file1:\n", '            print("Iteration", str(i), ": ", line)\n', "            i = i + 1;"],
       stream("Iteration 0 :  This is line 1\n\nIteration 1 :  This is line 2\n\nIteration 2 :  This is line 3"), 16),
    mc("We can use the method readlines() to save the text file to a list:"),
    cc(["# Read all lines and save as a list\n", "\n", 'with open(example1, "r") as file1:\n', "    FileasList = file1.readlines()"], [], 17),
    mc("Each element of the list corresponds to a line of text:"),
    cc(["# Print the first line\n", "\n", "FileasList[0]"], out("'This is line 1\\n'"), 18),
    cc(["# Print the second line\n", "\n", "FileasList[1]"], out("'This is line 2\\n'"), 19),
    cc(["# Print the third line\n", "\n", "FileasList[2]"], out("'This is line 3\\n'"), 20),
]
with open(base + r"\PY0101EN-4-1-ReadFile.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("ReadFile done")

# ============ PY0101EN-4-2-WriteFile ============
c = [
    mc("# Write and Save Files in Python"),
    mc("## Writing Files"),
    mc("We can write a file Example2.txt with the line:"),
    cc(["# Write line to file\n", "\n", "with open('Example2.txt', 'w') as writefile:\n", '    writefile.write("This is line A")'], [], 1),
    mc("We can read the file to see if it worked:"),
    cc(["# Read file\n", "\n", "with open('Example2.txt', 'r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A"), 2),
    mc("We can write multiple lines:"),
    cc(["# Write lines to file\n", "\n", "with open('Example2.txt', 'w') as writefile:\n", '    writefile.write("This is line A\\n")\n', '    writefile.write("This is line B\\n")'], [], 3),
    mc("You can check the file:"),
    cc(["# Check whether write to file\n", "\n", "with open('Example2.txt', 'r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A\nThis is line B"), 4),
    mc("By setting the mode argument to append a you can append a new line:"),
    cc(["# Write a new line to text file\n", "\n", "with open('Example2.txt', 'a') as testwritefile:\n", '    testwritefile.write("This is line C\\n")'], [], 5),
    mc("You can verify the file has changed:"),
    cc(["# Verify if the new line is in the text file\n", "\n", "with open('Example2.txt', 'r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A\nThis is line B\nThis is line C"), 6),
    mc("We write a list to a .txt file as follows:"),
    cc(["# Sample list of text\n", "\n", 'Lines = ["This is line A\\n", "This is line B\\n", "This is line C\\n"]\n', "Lines"],
       out("['This is line A\\n', 'This is line B\\n', 'This is line C\\n']"), 7),
    cc(["# Write the strings in the list to text file\n", "\n", "with open('Example2.txt', 'w') as writefile:\n", "    for line in Lines:\n", "        print(line)\n", "        writefile.write(line)"],
       stream("This is line A\n\nThis is line B\n\nThis is line C"), 8),
    mc("We can verify the file is written:"),
    cc(["# Verify if writing to file is successfully executed\n", "\n", "with open('Example2.txt', 'r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A\nThis is line B\nThis is line C"), 9),
    mc("We can again append to the file:"),
    cc(["# Append the line to the file\n", "\n", "with open('Example2.txt', 'a') as testwritefile:\n", '    testwritefile.write("This is line D\\n")'], [], 10),
    mc("We can see the results of appending:"),
    cc(["# Verify if the appending is successfully executed\n", "\n", "with open('Example2.txt', 'r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A\nThis is line B\nThis is line C\nThis is line D"), 11),
    mc("## Copy a File"),
    mc("Let's copy the file Example2.txt to the file Example3.txt:"),
    cc(["# Copy file to another\n", "\n", "with open('Example2.txt','r') as readfile:\n", "    with open('Example3.txt','w') as writefile:\n", "          for line in readfile:\n", "                writefile.write(line)"], [], 12),
    mc("We can read the file to see if everything works:"),
    cc(["# Verify if the copy is successfully executed\n", "\n", "with open('Example3.txt','r') as testwritefile:\n", "    print(testwritefile.read())"],
       stream("This is line A\nThis is line B\nThis is line C\nThis is line D"), 13),
]
with open(base + r"\PY0101EN-4-2-WriteFile.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("WriteFile done")

print("\nAll 4 notebooks + Example1.txt generated!")
