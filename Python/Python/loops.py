# 1. Print “Bright IT Career” 10 times (for loop)
for i in range(10):
    print("Bright IT Career")

# 2. Print 1 to 20 using while loop
i = 1
while i <= 20:
    print(i)
    i += 1

# 3. Equal (==) and Not Equal (!=)
a = 10
b = 20

print("a == b:", a == b)
print("a != b:", a != b)

# 4. Print odd and even numbers (1–20)
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")

# 5. Largest among three numbers
a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

# 6. Even numbers between 10 and 20 (while)
i = 10
while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1

# 7. Print 1 to 10 using do-while (Python alternative)
i = 1
while True:
    print(i)
    i += 1
    if i > 10:
        break

# 8. Armstrong number
num = 153
temp = num
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not Armstrong")

# 9. Prime number
num = 7
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime")

# 10. Palindrome number
num = 121
temp = num
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if rev == num:
    print("Palindrome")
else:
    print("Not Palindrome")

# 11. Even or Odd using switch (Python alternative)
num = 10

match num % 2:
    case 0:
        print("Even")
    case 1:
        print("Odd")

# 12. Gender (M/F) using switch (match)
gender = 'M'

match gender:
    case 'M':
        print("Male")
    case 'F':
        print("Female")
    case _:
        print("Invalid Input")