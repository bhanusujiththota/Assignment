#  1. Arithmetic Exception (without handling)

id="7b2u6d"
a = 10
b = 0

print(a / b)   


#  2. Handle Arithmetic Exception

id="6o4a0e"
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")


#  3. Method throws exception (no try block)

id="8e1ww0"
def test():
    return 10 / 0   

test()   


#  4. Multiple except blocks

id="p9u9m4"
try:
    x = int("abc")
    y = 10 / 0
except ValueError:
    print("Value Error occurred")
except ZeroDivisionError:
    print("Division Error occurred")


#  5. Throw exception with custom message

id="u3n8zy"
num = -5

if num < 0:
    raise Exception("Number cannot be negative")


#  6. Create your own exception

id="l2x6sj"
class MyException(Exception):
    pass

try:
    raise MyException("Custom Exception Occurred")
except MyException as e:
    print(e)


#  7. Program with finally block

id="htzmlk"
try:
    a = 10 / 2
    print(a)
except:
    print("Error")
finally:
    print("This always executes")


# ✅ 8. Generate Arithmetic Exception

id="rjofw0"
print(5 / 0)   


#  9. FileNotFoundException 

id="y0wr7n"
open("abc.txt", "r")   


#  10. ClassNotFoundException 

id="u3c3n4"
import non_existing_module   


#  11. IOException 

id="4dsg5c"
file = open("sample.txt", "r")
file.write("Hello")   


#  12. NoSuchFieldException 

id="s1lg4c"
class A:
    x = 10

obj = A()
print(obj.y)   
