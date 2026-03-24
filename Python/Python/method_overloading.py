#  1. Same method name, different number of parameters (same type)

id="9l2q0y"
def add(a, b, c=None):
    if c is None:
        print("Sum of 2 numbers:", a + b)
    else:
        print("Sum of 3 numbers:", a + b + c)



add(10, 20)
add(10, 20, 30)


#  2. Same method name, different number of parameters (different data types)

id="kq3qgm"
def display(a, b=None):
    if b is None:
        print("Single value:", a)
    else:
        print("Two values:", a, b)


display(10)            
display("Hello", 20)   

#  3. Same name, same number of parameters, same type
id="k22c45"
def show(a, b):
    print("First method:", a + b)

def show(a, b):
    print("Second method:", a * b)


show(10, 5)