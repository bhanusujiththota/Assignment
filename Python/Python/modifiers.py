#  1. PRIVATE fields & methods

class A:
    def __init__(self):
        self.__x = 10   

    def __private_method(self):
        print("Private method called")

    def main(self):
        print("Private field:", self.__x)
        self.__private_method()


obj = A()
obj.main()


class B(A):
    def access(self):
        print("Cannot access private members directly")


b = B()
b.access()


#  2. PROTECTED fields & methods

class A:
    def __init__(self):
        self._x = 20   

    def _protected_method(self):
        print("Protected method")


obj = A()
print("Access in same class:", obj._x)
obj._protected_method()


class B(A):
    def access(self):
        print("Access in child class:", self._x)
        self._protected_method()


b = B()
b.access()


class C:
    def access(self):
        obj = A()
        print("Access from other class:", obj._x)


c = C()
c.access()


#  3. PUBLIC fields & methods

class A:
    def __init__(self):
        self.x = 30   

    def display(self):
        print("Public method")


obj = A()

print("Public field:", obj.x)
obj.display()


class B:
    def access(self):
        obj = A()
        print("Access from another class:", obj.x)
        obj.display()


b = B()
b.access()
