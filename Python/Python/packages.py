#  1. Create Class 1 (class1.py)

class Class1:
    def __init__(self):
        print("Constructor of Class1")

    def display1(self):
        print("Method of Class1")


#  2. Create Class 2 (class2.py)

class Class2:
    def __init__(self):
        print("Constructor of Class2")

    def display2(self):
        print("Method of Class2")


#  3. Create **init**.py (inside my_package)

from .class1 import Class1
from .class2 import Class2


#  4. Main Program (main.py)

from my_package import Class1, Class2

obj1 = Class1()
obj1.display1()

obj2 = Class2()
obj2.display2()