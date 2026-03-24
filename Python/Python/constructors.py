#  1. Default, One-argument, Two-argument constructors

id="0rqj0u"
class A:
    def __init__(self, a=None, b=None):
        if a is None and b is None:
            print("Default Constructor")
        elif b is None:
            print("One Argument Constructor:", a)
        else:
            print("Two Argument Constructor:", a, b)



obj1 = A()          
obj2 = A(10)        
obj3 = A(10, 20)    


#  2. Call superclass constructor from child class

id="r7s7dq"
class A:
    def __init__(self):
        print("Constructor of A")


class B(A):
    def __init__(self):
        super().__init__()   
        print("Constructor of B")



obj = B()


#  3. Access modifiers in constructors (Python style)

id="l2n7aa"
class A:
    def __init__(self):        
        print("Public Constructor")

class B:
    def _init_(self):          
        print("Protected Constructor")

class C:
    def __init__(self):
        print("Default Constructor")

class D:
    def __init__(self):
        print("Private Constructor (simulated)")
    
    @classmethod
    def create(cls):
        return cls()



obj1 = A()
obj4 = D.create()

#  4. Attributes of a constructor

id="kqoyaq"
class Student:
    def __init__(self, name, age):
        self.name = name   
        self.age = age     

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Ibrahim", 22)
s1.display()
