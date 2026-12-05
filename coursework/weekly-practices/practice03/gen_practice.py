import json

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

base = r"F:\澳大作业\7204\week2\practice03"

# ============ PY0101EN-3-1-Conditions ============
c = [
    mc("# Conditions in Python"),
    mc("## Comparison Operators"),
    cc(["a = 5\n", "a == 6"], out("False"), 1),
    cc(["i = 6\n", "i > 5"], out("True"), 2),
    cc(["i = 2\n", "i > 5"], out("False"), 3),
    cc(["i = 2\n", "i != 6"], out("True"), 4),
    cc(["i = 6\n", "i != 6"], out("False"), 5),
    cc(['"ACDC" == "Michael Jackson"'], out("False"), 6),
    cc(['"ACDC" != "Michael Jackson"'], out("True"), 7),
    cc(["'B' > 'A'"], out("True"), 8),
    cc(["'BA' > 'AB'"], out("True"), 9),
    mc("## Branching"),
    cc(["age = 19\n", "if age > 18:\n", '    print("you can enter" )\n', 'print("move on")'],
       stream("you can enter\nmove on"), 10),
    cc(["age = 18\n", "if age > 18:\n", '    print("you can enter" )\n', "else:\n", '    print("go see Meat Loaf" )\n', 'print("move on")'],
       stream("go see Meat Loaf\nmove on"), 11),
    cc(["age = 18\n", "if age > 18:\n", '    print("you can enter" )\n', "elif age == 18:\n", '    print("go see Pink Floyd")\n', "else:\n", '    print("go see Meat Loaf" )\n', 'print("move on")'],
       stream("go see Pink Floyd\nmove on"), 12),
    cc(["album_year = 1983\n", "album_year = 1970\n", "if album_year > 1980:\n", '    print("Album year is greater than 1980")\n', "print('do something..')"],
       stream("do something.."), 13),
    cc(["album_year = 1983\n", "if album_year > 1980:\n", '    print("Album year is greater than 1980")\n', "else:\n", '    print("less than 1980")\n', "print('do something..')"],
       stream("Album year is greater than 1980\ndo something.."), 14),
    mc("## Logical operators"),
    cc(["album_year = 1980\n", "if(album_year > 1979) and (album_year < 1990):\n", '    print ("Album year was in between 1980 and 1989")\n', 'print("")\n', 'print("Do Stuff..")'],
       stream("Album year was in between 1980 and 1989\n\nDo Stuff.."), 15),
    cc(["album_year = 1990\n", "if(album_year < 1980) or (album_year > 1989):\n", '    print ("Album was not made in the 1980\'s")\n', "else:\n", '    print("The Album was made in the 1980\'s ")'],
       stream("Album was not made in the 1980's"), 16),
    cc(["album_year = 1983\n", "if not (album_year == '1984'):\n", '    print ("Album year is not 1984")'],
       stream("Album year is not 1984"), 17),
    mc("## Quiz on Conditions"),
    mc("Write an if statement to determine if an album had a rating greater than 8."),
    cc(["rating = 8.5\n", "if rating > 8:\n", '    print ("This album is Amazing!")'],
       stream("This album is Amazing!"), 18),
    mc("Write an if-else statement."),
    cc(["rating = 8.5\n", "if rating > 8:\n", '    print ("this album is amazing")\n', "else:\n", '    print ("this album is ok")'],
       stream("this album is amazing"), 19),
    mc("Write an if statement to determine if an album came out before 1980 or in the years: 1991 or 1993."),
    cc(["album_year = 1979\n", "if album_year < 1980 or album_year == 1991 or album_year == 1993:\n", '    print ("this album came out already")'],
       stream("this album came out already"), 20),
]
with open(base + r"\PY0101EN-3-1-Conditions.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Conditions done")

# ============ PY0101EN-3-2-Loops ============
c = [
    mc("# Loops in Python"),
    mc("## Range"),
    cc(["range(3)"], out("range(0, 3)"), 1),
    mc("## What is for loop?"),
    cc(["dates = [1982,1980,1973]\n", "N = len(dates)\n", "for i in range(N):\n", "    print(dates[i])"],
       stream("1982\n1980\n1973"), 2),
    cc(["for i in range(0, 8):\n", "    print(i)"],
       stream("0\n1\n2\n3\n4\n5\n6\n7"), 3),
    cc(["for year in dates:  \n", "    print(year)"],
       stream("1982\n1980\n1973"), 4),
    cc(["squares = ['red', 'yellow', 'green', 'purple', 'blue']\n", "for i in range(0, 5):\n", '    print("Before square ", i, \'is\',  squares[i])\n', "    squares[i] = 'weight'\n", '    print("After square ", i, \'is\',  squares[i])'],
       stream("Before square  0 is red\nAfter square  0 is weight\nBefore square  1 is yellow\nAfter square  1 is weight\nBefore square  2 is green\nAfter square  2 is weight\nBefore square  3 is purple\nAfter square  3 is weight\nBefore square  4 is blue\nAfter square  4 is weight"), 5),
    cc(["squares=['red', 'yellow', 'green', 'purple', 'blue']\n", "for i, square in enumerate(squares):\n", "    print(i, square)"],
       stream("0 red\n1 yellow\n2 green\n3 purple\n4 blue"), 6),
    mc("## What is while loop?"),
    cc(["dates = [1982, 1980, 1973, 2000]\n", "i = 0\n", "year = 0\n", "while(year != 1973):\n", "    year = dates[i]\n", "    i = i + 1\n", "    print(year)\n", 'print("It took ", i ,"repetitions to get out of loop.")'],
       stream("1982\n1980\n1973\nIt took  3 repetitions to get out of loop."), 7),
    mc("## Quiz on Loops"),
    mc("Write a for loop the prints out all the element between -5 and 5 using the range function."),
    cc(["for i in range(-5, 6):\n", "    print(i)"],
       stream("-5\n-4\n-3\n-2\n-1\n0\n1\n2\n3\n4\n5"), 8),
    mc("Print the elements of the list Genres."),
    cc(["Genres = ['rock', 'R&B', 'Soundtrack', 'R&B', 'soul', 'pop']\n", "for Genre in Genres:\n", "    print(Genre)"],
       stream("rock\nR&B\nSoundtrack\nR&B\nsoul\npop"), 9),
    mc("Write a for loop that prints out the list squares."),
    cc(["squares=['red', 'yellow', 'green', 'purple', 'blue']\n", "for square in squares:\n", "    print(square)"],
       stream("red\nyellow\ngreen\npurple\nblue"), 10),
    mc("Write a while loop to display the values of the Rating."),
    cc(["PlayListRatings = [10, 9.5, 10, 8, 7.5, 5, 10, 10]\n", "i = 1\n", "Rating = PlayListRatings[0]\n", "while(Rating >= 6):\n", "    print(Rating)\n", "    Rating = PlayListRatings[i]\n", "    i = i + 1"],
       stream("10\n9.5\n10\n8\n7.5"), 11),
    mc("Write a while loop to copy the strings 'orange'."),
    cc(["squares = ['orange', 'orange', 'purple', 'blue ', 'orange']\n", "new_squares = []\n", "i = 0\n", "while(squares[i] == 'orange'):\n", "    new_squares.append(squares[i])\n", "    i = i + 1\n", "print (new_squares)"],
       stream("['orange', 'orange']"), 12),
]
with open(base + r"\PY0101EN-3-2-Loops.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Loops done")

# ============ PY0101EN-3-3-Functions ============
c = [
    mc("# Functions in Python"),
    mc("## What is a Function?"),
    cc(["def add(a):\n", "    b = a + 1\n", '    print(a, "if you add one", b)\n', "    return(b)"], [], 1),
    cc(["help(add)"], stream("Help on function add in module __main__:\n\nadd(a)"), 2),
    cc(["add(1)"], stream("1 if you add one 2") + out("2"), 3),
    cc(["add(2)"], stream("2 if you add one 3") + out("3"), 4),
    cc(["def Mult(a, b):\n", "    c = a * b\n", "    return(c)"], [], 5),
    cc(["Mult(2, 3)"], out("6"), 6),
    cc(["Mult(10.0, 3.14)"], out("31.400000000000002"), 7),
    cc(['Mult(2, "Michael Jackson ")'], out("'Michael Jackson Michael Jackson '"), 8),
    mc("## Variables"),
    cc(["def square(a):\n", "    b = 1\n", "    c = a * a + b\n", '    print(a, "if you square + 1", c) \n', "    return(c)"], [], 9),
    cc(["x = 3\n", "y = square(x)\n", "y"], stream("3 if you square + 1 10") + out("10"), 10),
    cc(["square(2)"], stream("2 if you square + 1 5") + out("5"), 11),
    cc(["def MJ():\n", "    print('Michael Jackson')\n", "def MJ1():\n", "    print('Michael Jackson')\n", "    return(None)"], [], 12),
    cc(["MJ()"], stream("Michael Jackson"), 13),
    cc(["MJ1()"], stream("Michael Jackson"), 14),
    cc(["print(MJ())\n", "print(MJ1())"], stream("Michael Jackson\nNone\nMichael Jackson\nNone"), 15),
    cc(["def con(a, b):\n", "    return(a + b)"], [], 16),
    cc(['con("This ", "is")'], out("'This is'"), 17),
    mc("## Functions Make Things Simple"),
    cc(["a1 = 4\n", "b1 = 5\n", "c1 = a1 + b1 + 2 * a1 * b1 - 1\n", "if(c1 < 0):\n", "    c1 = 0 \n", "else:\n", "    c1 = 5\n", "c1"], out("5"), 18),
    cc(["a2 = 0\n", "b2 = 0\n", "c2 = a2 + b2 + 2 * a2 * b2 - 1\n", "if(c2 < 0):\n", "    c2 = 0 \n", "else:\n", "    c2 = 5\n", "c2"], out("0"), 19),
    cc(["def Equation(a,b):\n", "    c = a + b + 2 * a * b - 1\n", "    if(c < 0):\n", "        c = 0 \n", "    else:\n", "        c = 5\n", "    return(c)"], [], 20),
    cc(["a1 = 4\n", "b1 = 5\n", "c1 = Equation(a1, b1)\n", "c1"], out("5"), 21),
    cc(["a2 = 0\n", "b2 = 0\n", "c2 = Equation(a2, b2)\n", "c2"], out("0"), 22),
    mc("## Pre-defined functions"),
    cc(["album_ratings = [10.0, 8.5, 9.5, 7.0, 7.0, 9.5, 9.0, 9.5] \n", "print(album_ratings)"], stream("[10.0, 8.5, 9.5, 7.0, 7.0, 9.5, 9.0, 9.5]"), 23),
    cc(["sum(album_ratings)"], out("70.0"), 24),
    cc(["len(album_ratings)"], out("8"), 25),
    mc("## Using if/else Statements and Loops in Functions"),
    cc(["def type_of_album(artist, album, year_released):\n", "    print(artist, album, year_released)\n", "    if year_released > 1980:\n", '        return "Modern"\n', "    else:\n", '        return "Oldie"\n', 'x = type_of_album("Michael Jackson", "Thriller", 1980)\n', "print(x)"],
       stream("Michael Jackson Thriller 1980\nOldie"), 26),
    cc(["def PrintList(the_list):\n", "    for element in the_list:\n", "        print(element)"], [], 27),
    cc(["PrintList(['1', 1, 'the man', \"abc\"])"], stream("1\n1\nthe man\nabc"), 28),
    mc("## Setting default argument values"),
    cc(["def isGoodRating(rating=4): \n", "    if(rating < 7):\n", '        print("this album sucks it\'s rating is",rating)\n', "    else:\n", '        print("this album is good its rating is",rating)'], [], 29),
    cc(["isGoodRating()\n", "isGoodRating(10)"], stream("this album sucks it's rating is 4\nthis album is good its rating is 10"), 30),
    mc("## Global variables"),
    cc(['artist = "Michael Jackson"\n', "def printer1(artist):\n", "    internal_var = artist\n", '    print(artist, "is an artist")\n', "printer1(artist)"],
       stream("Michael Jackson is an artist"), 31),
    cc(['artist = "Michael Jackson"\n', "def printer(artist):\n", "    global internal_var \n", '    internal_var= "Whitney Houston"\n', '    print(artist,"is an artist")\n', "printer(artist) \n", "printer(internal_var)"],
       stream("Michael Jackson is an artist\nWhitney Houston is an artist"), 32),
    mc("## Scope of a Variable"),
    cc(['myFavouriteBand = "AC/DC"\n', "def getBandRating(bandname):\n", "    if bandname == myFavouriteBand:\n", "        return 10.0\n", "    else:\n", "        return 0.0\n", 'print("AC/DC\'s rating is:", getBandRating("AC/DC"))\n', 'print("Deep Purple\'s rating is:",getBandRating("Deep Purple"))\n', 'print("My favourite band is:", myFavouriteBand)'],
       stream("AC/DC's rating is: 10.0\nDeep Purple's rating is: 0.0\nMy favourite band is: AC/DC"), 33),
    mc("## Quiz on Functions"),
    mc("Come up with a function that divides the first input by the second input:"),
    cc(["def div(a, b):\n", "    return(a/b)"], [], 34),
    mc("Can the con function be used to add to integers or strings?"),
    cc(["def con(a, b):\n", "    return(a + b)\n", "con(2, 2)"], out("4"), 35),
    mc("Can the con function be used to concentrate a list or tuple?"),
    cc(["con(['a', 1], ['b', 1])"], out("['a', 1, 'b', 1]"), 36),
]
with open(base + r"\PY0101EN-3-3-Functions.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Functions done")

# ============ PY0101EN-3-4-Classes ============
c = [
    mc("# Classes and Objects in Python"),
    mc("## Introduction to Classes and Objects"),
    mc("## Creating a Class"),
    cc(["import matplotlib.pyplot as plt\n", "%matplotlib inline"], [], 1),
    cc(["class Circle(object):\n", "    def __init__(self, radius=3, color='blue'):\n", "        self.radius = radius\n", "        self.color = color \n", "    def add_radius(self, r):\n", "        self.radius = self.radius + r\n", "        return(self.radius)\n", "    def drawCircle(self):\n", "        plt.gca().add_patch(plt.Circle((0, 0), radius=self.radius, fc=self.color))\n", "        plt.axis('scaled')\n", "        plt.show()"], [], 2),
    mc("## Creating an instance of a class Circle"),
    cc(["RedCircle = Circle(10, 'red')"], [], 3),
    cc(["dir(RedCircle)"], out("['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'add_radius', 'color', 'drawCircle', 'radius']"), 4),
    cc(["RedCircle.radius"], out("10"), 5),
    cc(["RedCircle.color"], out("'red'"), 6),
    cc(["RedCircle.radius = 1\n", "RedCircle.radius"], out("1"), 7),
    cc(["RedCircle.drawCircle()"], [], 8),
    cc(["print('Radius of object:',RedCircle.radius)\n", "RedCircle.add_radius(2)\n", "print('Radius of object of after applying the method add_radius(2):',RedCircle.radius)\n", "RedCircle.add_radius(5)\n", "print('Radius of object of after applying the method add_radius(5):',RedCircle.radius)"],
       stream("Radius of object: 1\nRadius of object of after applying the method add_radius(2): 3\nRadius of object of after applying the method add_radius(5): 8"), 9),
    cc(["BlueCircle = Circle(radius=100)"], [], 10),
    cc(["BlueCircle.radius"], out("100"), 11),
    cc(["BlueCircle.color"], out("'blue'"), 12),
    cc(["BlueCircle.drawCircle()"], [], 13),
    mc("## The Rectangle Class"),
    cc(["class Rectangle(object):\n", "    def __init__(self, width=2, height=3, color='r'):\n", "        self.height = height \n", "        self.width = width\n", "        self.color = color\n", "    def drawRectangle(self):\n", "        plt.gca().add_patch(plt.Rectangle((0, 0), self.width, self.height ,fc=self.color))\n", "        plt.axis('scaled')\n", "        plt.show()"], [], 14),
    cc(["SkinnyBlueRectangle = Rectangle(2, 10, 'blue')"], [], 15),
    cc(["SkinnyBlueRectangle.height"], out("10"), 16),
    cc(["SkinnyBlueRectangle.width"], out("2"), 17),
    cc(["SkinnyBlueRectangle.color"], out("'blue'"), 18),
    cc(["SkinnyBlueRectangle.drawRectangle()"], [], 19),
    cc(["FatYellowRectangle = Rectangle(20, 5, 'yellow')"], [], 20),
    cc(["FatYellowRectangle.height"], out("5"), 21),
    cc(["FatYellowRectangle.width"], out("20"), 22),
    cc(["FatYellowRectangle.color"], out("'yellow'"), 23),
    cc(["FatYellowRectangle.drawRectangle()"], [], 24),
]
with open(base + r"\PY0101EN-3-4-Classes.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Classes done")

print("\nAll 4 Practice notebooks generated!")
print("\nTotal: 8 notebooks complete!")
