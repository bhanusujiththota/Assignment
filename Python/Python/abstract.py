#  1. Abstract class with abstract & non-abstract methods

id="0k7g0a"
from abc import ABC, abstractmethod

class A(ABC):

    @abstractmethod
    def abstract_method(self):
        pass

    def normal_method(self):
        print("This is a non-abstract method")


#  2. Subclass & access non-abstract method

id="x0r0tr"
class B(A):

    def abstract_method(self):
        print("Abstract method implemented in B")


obj = B()

obj.normal_method()


#  3. Call abstract method using child class object

id="9r1ncb"
obj = B()

obj.abstract_method()

#  4. Call both abstract & non-abstract methods

id="z0zmxq"
obj = B()

obj.abstract_method()   
obj.normal_method()     
