#1. Function for arithmetic operators (+, -, *, /)
def arithmetic(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    
    if b != 0:
        print("Division:", a / b)
    else:
        print("Division: Cannot divide by zero")

# Example
arithmetic(10, 5)

#2. Increment and Decrement operators (++, --)
def increment_decrement(x):
    print("Original value:", x)
    
    x += 1   # Increment
    print("After increment:", x)
    
    x -= 1   # Decrement
    print("After decrement:", x)

# Example
increment_decrement(10)

#3. Check if two numbers are equal
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == b:
    print("Both numbers are equal")
else:
    print("Numbers are not equal")

# 4. Program for relational operators (<, <=, >, >=)
a = 10
b = 20

print("a < b :", a < b)
print("a <= b:", a <= b)
print("a > b :", a > b)
print("a >= b:", a >= b)

# 5. Print smaller and larger number
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Larger number:", a)
    print("Smaller number:", b)
elif b > a:
    print("Larger number:", b)
    print("Smaller number:", a)
else:
    print("Both numbers are equal")