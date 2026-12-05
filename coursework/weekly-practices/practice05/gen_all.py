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

base = r"F:\澳大作业\7204\week2\practice05"

# ============ 5.1 Numpy 1D Quiz ============
c = [
    mc("<h3> Get to Know a numpy Array </h3>"),
    mc("cast the following list to a numpy array:"),
    cc(["import numpy as np\n", "a=[1,2,3,4,5]\n", "a = np.array(a)\n", "a"],
       out("array([1, 2, 3, 4, 5])"), 1),
    mc("1) type using the function type"),
    cc(["type(a)"], out("<class 'numpy.ndarray'>"), 2),
    mc("2) the shape of the array"),
    cc(["a.shape"], out("(5,)"), 3),
    mc("3) the type of data in the array"),
    cc(["a.dtype"], out("dtype('int64')"), 4),
    mc("4) find the mean of the array"),
    cc(["a.mean()"], out("3.0"), 5),
    mc("<h3> Creating and Plotting Functions </h3>"),
    mc("1) create the following functions using the numpy array x: y=sin(x)+2"),
    cc(["x=np.linspace(0,2*np.pi,100)\n", "y = np.sin(x) + 2\n", "y"],
       out("array([2.        , 2.06342392, 2.12659245, 2.18925124, 2.25114799,\n       2.31203344, 2.37166246, 2.42979491, 2.48619674, 2.54064082,\n       ...])"), 6),
    mc("2) plot the function"),
    cc(["import matplotlib.pyplot as plt\n", "%matplotlib inline  \n", "plt.plot(x, y)\n", "plt.show()"], [], 7),
]
with open(base + r"\5.1_notebook_quizz_numpy1d.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("5.1 done")

# ============ 5.2 Numpy 2D Quiz ============
c = [
    mc("<h3> Get to Know a numpy Array </h3>"),
    mc("You will use the numpy array A for the following"),
    cc(["import numpy as np\n", "A=np.array([[11,12],[21,22],[31,32]])\n", "A"],
       out("array([[11, 12],\n       [21, 22],\n       [31, 32]])"), 1),
    mc("1) type using the function type"),
    cc(["type(A)"], out("<class 'numpy.ndarray'>"), 2),
    mc("2) the shape of the array"),
    cc(["A.shape"], out("(3, 2)"), 3),
    mc("3) the type of data in the array"),
    cc(["A.dtype"], out("dtype('int64')"), 4),
    mc("4) Find the second row of the numpy array A:"),
    cc(["A[1]"], out("array([21, 22])"), 5),
    mc("<h3> Two kinds of Multiplying </h3>"),
    mc("you will use the following numpy arrays for the next questions"),
    cc(["A=np.array([[11,12],[21,22]])\n", "B=np.array([[1, 0],[0,1]])"], [], 6),
    mc("1) multiply array A and B"),
    cc(["A*B"], out("array([[11,  0],\n       [ 0, 22]])"), 7),
    mc("2) matrix multiplication"),
    cc(["np.dot(A,B)\n", "np.dot(B,A)"],
       out("array([[11, 12],\n       [21, 22]])"), 8),
]
with open(base + r"\5.2_notebook_quizz_numpy2d.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("5.2 done")

# ============ PY0101EN-5-1-Numpy1D ============
c = [
    mc("# 1D Numpy in Python"),
    mc("## Preparation"),
    cc(["import time \n", "import sys\n", "import numpy as np \n", "\n", "import matplotlib.pyplot as plt\n", "%matplotlib inline"], [], 1),
    cc(["def Plotvec1(u, z, v):\n", "    ax = plt.axes()\n", "    ax.arrow(0, 0, *u, head_width=0.05, color='r', head_length=0.1)\n", "    plt.text(*(u + 0.1), 'u')\n", "    ax.arrow(0, 0, *v, head_width=0.05, color='b', head_length=0.1)\n", "    plt.text(*(v + 0.1), 'v')\n", "    ax.arrow(0, 0, *z, head_width=0.05, head_length=0.1)\n", "    plt.text(*(z + 0.1), 'z')\n", "    plt.ylim(-2, 2)\n", "    plt.xlim(-2, 2)\n", "\n", "def Plotvec2(a,b):\n", "    ax = plt.axes()\n", "    ax.arrow(0, 0, *a, head_width=0.05, color ='r', head_length=0.1)\n", "    plt.text(*(a + 0.1), 'a')\n", "    ax.arrow(0, 0, *b, head_width=0.05, color ='b', head_length=0.1)\n", "    plt.text(*(b + 0.1), 'b')\n", "    plt.ylim(-2, 2)\n", "    plt.xlim(-2, 2)"], [], 2),
    mc("## What is Numpy?"),
    cc(["a = [\"0\", 1, \"two\", \"3\", 4]"], [], 3),
    cc(["print(\"a[0]:\", a[0])\n", "print(\"a[1]:\", a[1])\n", "print(\"a[2]:\", a[2])\n", "print(\"a[3]:\", a[3])\n", "print(\"a[4]:\", a[4])"],
       stream("a[0]: 0\na[1]: 1\na[2]: two\na[3]: 3\na[4]: 4"), 4),
    cc(["import numpy as np "], [], 5),
    cc(["a = np.array([0, 1, 2, 3, 4])\n", "a"], out("array([0, 1, 2, 3, 4])"), 6),
    cc(["print(\"a[0]:\", a[0])\n", "print(\"a[1]:\", a[1])\n", "print(\"a[2]:\", a[2])\n", "print(\"a[3]:\", a[3])\n", "print(\"a[4]:\", a[4])"],
       stream("a[0]: 0\na[1]: 1\na[2]: 2\na[3]: 3\na[4]: 4"), 7),
    mc("### Type"),
    cc(["type(a)"], out("<class 'numpy.ndarray'>"), 8),
    cc(["a.dtype"], out("dtype('int64')"), 9),
    cc(["b = np.array([3.1, 11.02, 6.2, 213.2, 5.2])"], [], 10),
    cc(["type(b)"], out("<class 'numpy.ndarray'>"), 11),
    cc(["b.dtype"], out("dtype('float64')"), 12),
    mc("### Assign value"),
    cc(["c = np.array([20, 1, 2, 3, 4])\n", "c"], out("array([20,  1,  2,  3,  4])"), 13),
    cc(["c[0] = 100\n", "c"], out("array([100,   1,   2,   3,   4])"), 14),
    cc(["c[4] = 0\n", "c"], out("array([100,   1,   2,   3,   0])"), 15),
    mc("### Slicing"),
    cc(["d = c[1:4]\n", "d"], out("array([1, 2, 3])"), 16),
    cc(["c[3:5] = 300, 400\n", "c"], out("array([100,   1,   2, 300, 400])"), 17),
    mc("### Assign Value with List"),
    cc(["select = [0, 2, 3]"], [], 18),
    cc(["d = c[select]\n", "d"], out("array([100,   2, 300])"), 19),
    cc(["c[select] = 100000\n", "c"], out("array([100000,      1, 100000, 100000,    400])"), 20),
    mc("### Other Attributes"),
    cc(["a = np.array([0, 1, 2, 3, 4])\n", "a"], out("array([0, 1, 2, 3, 4])"), 21),
    cc(["a.size"], out("5"), 22),
    cc(["a.ndim"], out("1"), 23),
    cc(["a.shape"], out("(5,)"), 24),
    cc(["a = np.array([1, -1, 1, -1])"], [], 25),
    cc(["mean = a.mean()\n", "mean"], out("0.0"), 26),
    cc(["standard_deviation=a.std()\n", "standard_deviation"], out("1.0"), 27),
    cc(["b = np.array([-1, 2, 3, 4, 5])\n", "b"], out("array([-1,  2,  3,  4,  5])"), 28),
    cc(["max_b = b.max()\n", "max_b"], out("5"), 29),
    cc(["min_b = b.min()\n", "min_b"], out("-1"), 30),
    mc("## Numpy Array Operations"),
    mc("### Array Addition"),
    cc(["u = np.array([1, 0])\n", "u"], out("array([1, 0])"), 31),
    cc(["v = np.array([0, 1])\n", "v"], out("array([0, 1])"), 32),
    cc(["z = u + v\n", "z"], out("array([1, 1])"), 33),
    cc(["Plotvec1(u, z, v)"], [], 34),
    mc("### Array Multiplication"),
    cc(["y = np.array([1, 2])\n", "y"], out("array([1, 2])"), 35),
    cc(["z = 2 * y\n", "z"], out("array([2, 4])"), 36),
    mc("### Product of Two Numpy Arrays"),
    cc(["u = np.array([1, 2])\n", "u"], out("array([1, 2])"), 37),
    cc(["v = np.array([3, 2])\n", "v"], out("array([3, 2])"), 38),
    cc(["z = u * v\n", "z"], out("array([3, 4])"), 39),
    mc("### Dot Product"),
    cc(["np.dot(u, v)"], out("7"), 40),
    mc("### Adding Constant to a Numpy Array"),
    cc(["u = np.array([1, 2, 3, -1]) \n", "u"], out("array([ 1,  2,  3, -1])"), 41),
    cc(["u + 1"], out("array([2, 3, 4, 0])"), 42),
    mc("## Mathematical Functions"),
    cc(["np.pi"], out("3.141592653589793"), 43),
    cc(["x = np.array([0, np.pi/2 , np.pi])"], [], 44),
    cc(["y = np.sin(x)\n", "y"], out("array([0.0000000e+00, 1.0000000e+00, 1.2246468e-16])"), 45),
    mc("## Linspace"),
    cc(["np.linspace(-2, 2, num=5)"], out("array([-2., -1.,  0.,  1.,  2.])"), 46),
    cc(["np.linspace(-2, 2, num=9)"], out("array([-2. , -1.5, -1. , -0.5,  0. ,  0.5,  1. ,  1.5,  2. ])"), 47),
    cc(["x = np.linspace(0, 2*np.pi, num=100)"], [], 48),
    cc(["y = np.sin(x)"], [], 49),
    cc(["plt.plot(x, y)"], [], 50),
    mc("## Quiz on 1D Numpy Array"),
    mc("Implement the following vector subtraction in numpy: u-v"),
    cc(["u = np.array([1, 0])\n", "v = np.array([0, 1])\n", "u - v"], out("array([ 1, -1])"), 51),
    mc("Multiply the numpy array z with -2:"),
    cc(["z = np.array([2, 4])\n", "-2 * z"], out("array([-4, -8])"), 52),
    mc("Consider the list [1, 2, 3, 4, 5] and [1, 0, 1, 0, 1], and cast both lists to a numpy array then multiply them together:"),
    cc(["a = np.array([1, 2, 3, 4, 5])\n", "b = np.array([1, 0, 1, 0, 1])\n", "a * b"], out("array([1, 0, 3, 0, 5])"), 53),
    mc("Convert the list [-1, 1] and [1, 1] to numpy arrays a and b. Then, plot the arrays as vectors and find the dot product:"),
    cc(["a = np.array([-1, 1])\n", "b = np.array([1, 1])\n", "Plotvec2(a, b)\n", 'print("The dot product is", np.dot(a,b))'],
       stream("The dot product is 0"), 54),
    mc("Convert the list [1, 0] and [0, 1] to numpy arrays a and b. Then plot and find the dot product:"),
    cc(["a = np.array([1, 0])\n", "b = np.array([0, 1])\n", "Plotvec2(a, b)\n", 'print("The dot product is", np.dot(a, b))'],
       stream("The dot product is 0"), 55),
    mc("Convert the list [1, 1] and [0, 1] to numpy arrays a and b. Then plot and find the dot product:"),
    cc(["a = np.array([1, 1])\n", "b = np.array([0, 1])\n", "Plotvec2(a, b)\n", 'print("The dot product is", np.dot(a, b))'],
       stream("The dot product is 1"), 56),
    mc("Why are the results of the dot product for [-1, 1] and [1, 1] and the dot product for [1, 0] and [0, 1] zero, but not zero for [1, 1] and [0, 1]?"),
    cc(["# The vectors used for question 4 and 5 are perpendicular. As a result, the dot product is zero."], [], 57),
]
with open(base + r"\PY0101EN-5-1-Numpy1D.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Numpy1D done")

# ============ PY0101EN-5-2-Numpy2D ============
c = [
    mc("# 2D Numpy in Python"),
    mc("## Create a 2D Numpy Array"),
    cc(["import numpy as np \n", "import matplotlib.pyplot as plt"], [], 1),
    cc(["a = [[11, 12, 13], [21, 22, 23], [31, 32, 33]]\n", "a"],
       out("[[11, 12, 13], [21, 22, 23], [31, 32, 33]]"), 2),
    cc(["A = np.array(a)\n", "A"],
       out("array([[11, 12, 13],\n       [21, 22, 23],\n       [31, 32, 33]])"), 3),
    cc(["A.ndim"], out("2"), 4),
    cc(["A.shape"], out("(3, 3)"), 5),
    cc(["A.size"], out("9"), 6),
    mc("## Accessing different elements of a Numpy Array"),
    cc(["A[1, 2]"], out("23"), 7),
    cc(["A[1][2]"], out("23"), 8),
    cc(["A[0][0]"], out("11"), 9),
    cc(["A[0][0:2]"], out("array([11, 12])"), 10),
    cc(["A[0:2, 2]"], out("array([13, 23])"), 11),
    mc("## Basic Operations"),
    cc(["X = np.array([[1, 0], [0, 1]]) \n", "X"],
       out("array([[1, 0],\n       [0, 1]])"), 12),
    cc(["Y = np.array([[2, 1], [1, 2]]) \n", "Y"],
       out("array([[2, 1],\n       [1, 2]])"), 13),
    cc(["Z = X + Y\n", "Z"],
       out("array([[3, 1],\n       [1, 3]])"), 14),
    cc(["Y = np.array([[2, 1], [1, 2]]) \n", "Y"],
       out("array([[2, 1],\n       [1, 2]])"), 15),
    cc(["Z = 2 * Y\n", "Z"],
       out("array([[4, 2],\n       [2, 4]])"), 16),
    cc(["Y = np.array([[2, 1], [1, 2]]) \n", "Y"],
       out("array([[2, 1],\n       [1, 2]])"), 17),
    cc(["X = np.array([[1, 0], [0, 1]]) \n", "X"],
       out("array([[1, 0],\n       [0, 1]])"), 18),
    cc(["Z = X * Y\n", "Z"],
       out("array([[2, 0],\n       [0, 2]])"), 19),
    cc(["A = np.array([[0, 1, 1], [1, 0, 1]])\n", "A"],
       out("array([[0, 1, 1],\n       [1, 0, 1]])"), 20),
    cc(["B = np.array([[1, 1], [1, 1], [-1, 1]])\n", "B"],
       out("array([[ 1,  1],\n       [ 1,  1],\n       [-1,  1]])"), 21),
    cc(["Z = np.dot(A,B)\n", "Z"],
       out("array([[0, 2],\n       [0, 2]])"), 22),
    cc(["np.sin(Z)"],
       out("array([[0.        , 0.90929743],\n       [0.        , 0.90929743]])"), 23),
    cc(["C = np.array([[1,1],[2,2],[3,3]])\n", "C"],
       out("array([[1, 1],\n       [2, 2],\n       [3, 3]])"), 24),
    cc(["C.T"],
       out("array([[1, 2, 3],\n       [1, 2, 3]])"), 25),
]
with open(base + r"\PY0101EN-5-2-Numpy2D.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb(c), f, ensure_ascii=False, indent=1)
print("Numpy2D done")

print("\nAll 4 notebooks generated!")
