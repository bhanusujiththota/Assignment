#1. Program to print your name

print("My name is Ibrahim")

#2. Single-line and Multi-line comments

# This is a single-line comment

"""
This is a multi-line comment
It can span multiple lines
"""

print("Comments example")

# 3. Variables with different data types

# Integer
a = 10

# Boolean
b = True

# Char (Python doesn't have char, use string of length 1)
c = 'A'

# Float
d = 10.5

# Double (Python uses float for double)
e = 20.123456

print("Integer:", a)
print("Boolean:", b)
print("Char:", c)
print("Float:", d)
print("Double:", e)

#4. Local and Global variables (Same name)

x = 100   # Global variable

def my_function():
    x = 50   # Local variable (same name)
    print("Local x:", x)

my_function()

print("Global x:", x)