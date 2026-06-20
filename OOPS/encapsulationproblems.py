'''
Student marks validator
Create a class named as student :
Requirements are:
1.private variables--->__marks
methods set_marks(marks)
method get_marks()

rules:
Marks must be btw 0-100
otherwise print
Invalid marks

Example:Input[85]---->85

'''
class Student:
    def __init__(self):
        self.__marks = 0

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

marks=int(input())   
s1 = Student()
s1.set_marks(marks)
s1.get_marks()
if 0<=marks <=100:
    print(s1.get_marks())



#create a class named as Employee
# requirements:
#1.private var- __salary
#2.salary should be < 15000
#3.method increase_salary(percent)
class Employee:
    def __init__(self):
        self.__salary =  0       
    def set_salary(self,salary):
        if salary >= 1500:
            self.__salary = salary
        else:
            print("invalid salary")
    def increase_salary(self,percent):
        self.__salary += (self.__salary*percent/100)
    def get_salary(self):
        return self.__salary
salary = int(input())
percent = int(input())   
e1 = Employee()
e1.set_salary(salary)
if salary >= 15000:
    e1.increase_salary(percent)
    print(e1.get_salary())



'''
pasword manager

create a clas pawordmanager
Rules:
1.minimum 8 chracters
2.one upper case
2.one lower case
4.one digit

if Invalid
weak password
else:
    password set successfully 
'''
class PasswordManager:
    def __init__(self):
        self.__Password=""
    
    def set_password(self,password):
        upper=False
        lower=False
        digit=False
        if len(password)<8:
            print("Weak Password")
            return
        for ch in password:
            if ch.isupper():
                upper = True
            elif ch.islower():
                lower = True
            elif ch.isdigit():
                digit=True

        if upper and lower and digit:
            self.password=password
            print("Password set successfully")
        else:
            print("Weak password")
    def get_password(self):
        return self.__Password
    
password = input()

password1=PasswordManager()
password1.set_password(password)


'''
problem-4
E-Commerce shopping cart
create a class named as ShoppingCart
Features:
1.private var- _total
2.add item
3.remove the items
4.apply discount

Rules:
1.Total should never become zero
2.Discount only if total>1000
methods:
1.add-item(price)
2.remove_item(price)
3.apply_discount(price)
4.get_total()

'''
class ShoppingCart:
    def __init__(self):
        self.__total = 0
    def add_item(self, price):
        if price > 0:
            self.__total += price
    def remove_item(self, price):
        if price <= self.__total :
            self.__total =- price
    def apply_discount(self,percent):      
        if self.__total>1000:
            self.total-=(self.__total*percent/100)
    def get_total(self):
        return self.__total
n=int(input())
cart=ShoppingCart()
for _ in range(n):
    price = float(input())
    cart.add_item(price)
remove_price=float(input())
cart.remove_item(remove_price)
discount=float(input())
cart.apply_discount(discount)
print(cart.get_total())
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
