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

# ============ 3.1 Conditions Quiz ============
cells = [
    mc("<h3 align=center>Comparison operations</h3>"),
    mc("Find the value of <code>i</code> that produces a <code>True</code>"),
    cc(["i=101\n", "i>100"], out("True"), 1),
    mc("<h3 align=center>Branching </h3>"),
    mc('Find the value of <code>x</code> that prints the statement: <code>"this is a"</code>'),
    cc(["x='a'\n", "if(x=='a'):\n", '    print("this is a")\n', "else:\n", '    print("this is not a")'],
       stream("this is a"), 2),
    mc("<h3 align=center>Logic Operators</h3>"),
    mc("find the value of <code>y</code> that produces a <code>True</code> statement"),
    cc(["y=5\n", "x=1\n", "x>0 and y<10"], out("True"), 3),
]
with open(base + r"\3.1_notebook_quizz__Conditions_and_Branching.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(cells), f, ensure_ascii=False, indent=1)
print("3.1 done")

# ============ 3.2 Loops Quiz ============
cells = [
    mc("<h3 align=center>For Loops </h3>"),
    mc("Use loops to print out the elements in the list <code>A</code>"),
    cc(["A=[1,2,3,4,5]\n", "for x in A:\n", "    print(x)"], stream("1\n2\n3\n4\n5"), 1),
    mc("<h3 align=center>While Loops</h3>"),
    mc("Find the value of <code> x </code> that will print out the sequence <code> 1,2,..,10 </code>"),
    cc(["x=11\n", "y=1\n", "while(y< x):\n", "    print(y)\n", "    y=y+1"],
       stream("1\n2\n3\n4\n5\n6\n7\n8\n9\n10"), 2),
]
with open(base + r"\3.2_notebook_quizz__Loops.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(cells), f, ensure_ascii=False, indent=1)
print("3.2 done")

# ============ 3.3 Functions Quiz ============
cells = [
    mc("<h3 align=center>Function</h3>"),
    mc("complete the function <code> f </code> so that it returns the product of <code> a </code> and <code> b </code>"),
    cc(["def f(a,b):\n", "    return a*b"], [], 1),
    mc("test the function using the next cell:"),
    cc(["a=4\n", "b=2\n", "\n", "if a*b==f(a,b):   \n", '    print("correct")   \n', "else:    \n", '    print("incorrect")'],
       stream("correct"), 2),
    mc("Complete the function <code> g </code> such that the input <code> c </code> is a list of integers and the output is the sum of all the elements in the list"),
    cc(["def g(c):\n", "    return sum(c)"], [], 3),
    mc("test the function using the next cell:"),
    cc(["c=[1,2,3,4,5]\n", "\n", "if sum(c)==g(c):   \n", '    print("correct")   \n', "else:    \n", '    print("incorrect")'],
       stream("correct"), 4),
]
with open(base + r"\3.3_notebook_quizz_functions.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(cells), f, ensure_ascii=False, indent=1)
print("3.3 done")

# ============ 3.4 Objects Quiz ============
cells = [
    mc("You will need the class Car for the next exercises."),
    cc(["class Car(object):\n", "    def __init__(self,make,model,color):\n", "        self.make=make;\n", "        self.model=model;\n", "        self.color=color;\n", "        self.owner_number=0 \n", "    def car_info(self):\n", '        print("make: ",self.make)\n', '        print("model:", self.model)\n', '        print("color:",self.color)\n', '        print("number of owners:",self.owner_number)\n', "    def sell(self):\n", "        self.owner_number=self.owner_number+1"], [], 1),
    mc("<h3> Create a Car object </h3>"),
    mc("Create a <code> Car </code> object my_car with the given data attributes:"),
    cc(["make=\"BMW\"\n", "model=\"M3\"\n", "color=\"red\"\n", "my_car = Car(make, model, color)"], [], 2),
    mc("<h3> Data Attributes </h3>"),
    mc("Use the method car_info() to print out the data attributes"),
    cc(["my_car.car_info()"], stream("make:  BMW\nmodel: M3\ncolor: red\nnumber of owners: 0"), 3),
    mc("<h3> Methods  </h3>"),
    mc("Call the method <code> sell() </code> in the loop, then call the method <code> car_info()</code> again"),
    cc(["for i in range(5):\n", "    my_car.sell()\n", "my_car.car_info()"],
       stream("make:  BMW\nmodel: M3\ncolor: red\nnumber of owners: 5"), 4),
]
with open(base + r"\3.4_notebook_quizz_objects.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(cells), f, ensure_ascii=False, indent=1)
print("3.4 done")

print("\nAll 4 Quiz notebooks generated!")
