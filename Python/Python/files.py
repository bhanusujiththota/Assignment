#  1. Read a text file

id="8ksdox"
file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()


#  2. Write text to .txt file (InputStream equivalent)


id="09o6nu"
text = input("Enter text: ")

file = open("sample.txt", "w")
file.write(text)
file.close()

print("Data written successfully")


#  3. Read a file using stream (line by line)

id="aq90yy"
file = open("sample.txt", "r")

for line in file:
    print(line.strip())

file.close()


#  4. Random access file (read from any position)

id="3lwywe"
file = open("sample.txt", "r")

file.seek(5)   
print(file.read())

file.close()


#  5. Read file from a particular index using seek()

id="e7uow5"
file = open("sample.txt", "r")

file.seek(10)   
data = file.read(5)   

print(data)

file.close()


#  6. Check read & write permissions

id="r6nv95"
import os

file_path = "sample.txt"

print("Readable:", os.access(file_path, os.R_OK))
print("Writable:", os.access(file_path, os.W_OK))
