#  1. Create a dictionary (Student ID → Name)

id="t9c3tq"
students = {
    101: "Ibrahim",
    102: "Ali",
    103: "Ahmed",
    104: "Sara",
    105: "Zara"
}

print(students)

#  1.1 Add values to dictionary

id="2k32t3"
students[106] = "Khan"
print(students)


#  1.2 Update values in dictionary

id="qg3u2a"
students[101] = "Ibrahim Khan"
print(students)


#  1.3 Access values

id="8z1z5e"
print(students[102])          
print(students.get(103))      


#  1.4 Nested dictionary

id="o8rj0v"
students_nested = {
    101: {"name": "Ibrahim", "age": 22},
    102: {"name": "Ali", "age": 23}
}

print(students_nested)


#  1.5 Access nested dictionary values

id="o4f3z3"
print(students_nested[101]["name"])
print(students_nested[102]["age"])


#  1.6 Print keys of dictionary

id="z8d2g1"
print(students.keys())


#  1.7 Delete a value from dictionary

id="s2k9a2"
del students[105]
print(students)
