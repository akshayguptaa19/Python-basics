#1. Python Basics / Print
print("My name is Akshay and I am 19 years old")

name = "Akshay"
age = 19
print("My name is", name, "and I am", age, "years old")


print("*")
print("**")
print("***")
print("****")


num = int(input("Enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)



item = "Pen"
price = 10
quantity = 5

total = price * quantity

print("Item:", item)
print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)


# 2. Variables & Data Types
name = "Akshay"      # string
age = 19             # int
height = 5.8         # float
is_student = True    # boolean

print(name, age, height, is_student)

a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

sum = num1 + num2
print("Sum =", sum)

p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time: "))

si = (p * r * t) / 100
print("Simple Interest =", si)


value = input("Enter something: ")
print("Data type is:", type(value))


# # 3. Input & Output
name = input("Enter your name: ")
print("Hello", name)


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)



m1 = int(input("Enter marks 1: "))
m2 = int(input("Enter marks 2: "))
m3 = int(input("Enter marks 3: "))

total = m1 + m2 + m3
print("Total Marks =", total)



salary = float(input("Enter monthly salary: "))

yearly = salary * 12
print("Yearly Income =", yearly)



name = input("Name: ")
age = input("Age: ")
city = input("City: ")

print("----- User Profile -----")
print("Name:", name)
print("Age:", age)
print("City:", city)


# # 4. Operators
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is greater")
else:
    print(b, "is greater")


num = int(input("Enter number: "))

if 10 <= num <= 50:
    print("Number is between 10 and 50")
else:
    print("Not in range")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result =", a + b)
elif op == "-":
    print("Result =", a - b)
elif op == "*":
    print("Result =", a * b)
elif op == "/":
    print("Result =", a / b)
else:
    print("Invalid operator")
