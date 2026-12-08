# 1
name = "Priti"
Exp = 2.5
role = "QA Engineer"
Python_Knowledge = "Yes"

print(name)
print(Exp)
print(role)
print(Python_Knowledge)

# 2
a = 10
b = 20

print(a+b)
print(a-b)
print(a*b)
print(a/b)

# 3
number = int(input("Enter the number : "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

#4

Math = 50
Science = 70
English = 60

total = Math+Science+English

print("Total marks : " ,Math+Science+English)

Average = total/3

print(Average)

# 5
a = 10
b = 20

a = a + b   # a = 30
b = a - b   # b = 30 - 20 = 10
a = a - b   # a = 30 - 10 = 20

print("a =", a)  # 20
print("b =", b)  # 10


username = input("Enter username: ")
password = input("Enter password : ")

if username == username and password == password : 
    print("Login Successfull")

else:
    print("Invalid Username or password")