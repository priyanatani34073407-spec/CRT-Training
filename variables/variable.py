x = 100 
print(x)

_name = "Guna sri"
print(_name)

#2name : should not start a variable with number 

first_name = "Guna sri"   #valid

# @name: we should not start with special characters 

age = 26
Age = 28       #case sensitive

print(age)

print(Age)  

# if : keywords cannot be used as varaiables name

#in python for input by default it  takes string
a = input("Enter the value")
b = input("Enter the number")
print(a+b)
#10
#20

#Typecasting: converting one data type into another datatype

x = int(input("Enter the value of x:"))
y = int(input("Enter the value of y:"))
print(x+y)

#write the program to greet the user by taking input

#"Guna sri"
#hello "Guna sri"

name = input("Enter the name:")
print("hello",name)

#sring ---> float

price = float(input("Enter the price:"))
print(type(price))

#int  ----> string 
x = str(100)

#write a program to perform average of a number (3)

n = int(input("Enter the value n:"))
x = int(input("Enter the value x:"))
y = int(input("Enter the value y:"))

avg = n+x+y/3

print(avg)

x = 10
y = x
z = 5

# what is y?