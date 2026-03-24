#  1. Define a static variable and access through class

class Demo:
    x = 100   

print("Access through class:", Demo.x)

#  2. Define a static variable and access through instance

class Demo:
    x = 200   

obj = Demo()

print("Access through instance:", obj.x)


# 3. Define a static variable and change within instance

class Demo:
    x = 300   

obj = Demo()

obj.x = 400

print("Value using object:", obj.x)
print("Value using class:", Demo.x)


# 4. Define a static variable and change within class

class Demo:
    x = 500   

Demo.x = 600

obj = Demo()

print("Value using class:", Demo.x)
print("Value using object:", obj.x)



