#  1. Inheritance + Method Overriding

id="b4vpx9"
class A:
    def method1(self):
        print("A - Method 1")

    def method2(self):
        print("A - Method 2")

    def show(self):   
        print("A - Show Method")


class B(A):
    def method3(self):
        print("B - Method 1")

    def method4(self):
        print("B - Method 2")

    def show(self):  
        print("B - Show Method")


class C(B):
    def method5(self):
        print("C - Method 1")

    def method6(self):
        print("C - Method 2")

    def show(self):   
        print("C - Show Method")


#  2. Main method (objects & calling methods)

id="2lqsbk"
objA = A()
objB = B()
objC = C()

print("---- A Object ----")
objA.method1()
objA.method2()
objA.show()

print("---- B Object ----")
objB.method1()   
objB.method2()
objB.method3()
objB.method4()
objB.show()

print("---- C Object ----")
objC.method1()
objC.method2()
objC.method3()
objC.method4()
objC.method5()
objC.method6()
objC.show()


#  3. Runtime Polymorphism (Superclass reference)


id="sz8v1m"
ref = B()   
ref.show()  

ref = C()
ref.show()  


#  4. Runtime Polymorphism with Data Members

id="u0u38c"
class A:
    x = 10

class B(A):
    x = 20

class C(B):
    x = 30

ref = A()
print("A x:", ref.x)

ref = B()
print("B x:", ref.x)

ref = C()
print("C x:", ref.x)
