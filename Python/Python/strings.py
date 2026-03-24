#  1. Different ways of creating a string

id="9clqj1"
s1 = "Hello"
s2 = 'World'
s3 = """Multi-line
String"""

print(s1, s2, s3)


#  2. Concatenating two strings using +

id="6dltj6"
a = "Hello"
b = "World"

c = a + " " + b
print(c)


#  3. Finding the length of the string

id="q1x8on"
s = "Python"
print("Length:", len(s))


# 4. Extract substring

id="pmc9y1"
s = "Hello World"

print(s[0:5])   # Hello
print(s[6:])    # World


#  5. Searching in string using index()

id="e9v5jz"
s = "Hello World"

print(s.index("World"))   


#  6. Matching string with Regular Expression

id="vnhc8s"
import re

s = "Hello123"

pattern = r"[A-Za-z0-9]+"

if re.fullmatch(pattern, s):
    print("Match")
else:
    print("Not Match")


#  7. Comparing strings

id="4m0m2d"
a = "hello"
b = "hello"

print(a == b)   
print(a != b)   


#  8. startswith(), endswith() and compare

id="8n5qk2"
s = "Hello World"

print(s.startswith("Hello"))
print(s.endswith("World"))

a = "apple"
b = "banana"

if a < b:
    print("a comes before b")


#  9. Trimming string (strip)

id="1qk0sh"
s = "   Hello   "

print(s.strip())      
print(s.lstrip())     
print(s.rstrip())     


#  10. Replacing characters

id="h9a4kz"
s = "Hello World"

print(s.replace("World", "Python"))


#  11. Splitting string

id="9evz7n"
s = "apple,banana,mango"

result = s.split(",")
print(result)


#  12. Convert integer to string

id="ovbz3y"
num = 100

s = str(num)
print(s, type(s))


#  13. Uppercase and Lowercase

id="cb9n3v"
s = "Hello"

print(s.upper())
print(s.lower())
