#Name Mangling
'''
__marks
   |
_Student__marks
'''
'''
Prevent:
accidental direct access
accidental overriding
'''
'''
#can i access private var inside the class
class Student:
    def __init__(self):
        self.marks=90

    def show(self):
        print(self.__marks)


s1=Student()
s1.show() #accesed with the same class 
#try to access using name mangaling
class Student:
    def __init__(self):
        self.__marks=90

s1=Student()
#I am using name mangaling to access
print(s1._Student__marks)
'''
'''
self.__marks
    |
python will convert
    |
self._Student__marks


'''
'''
Access Modifiers        |   Syntax     |  Accessible Outside
1.pubilc                   variable          yes
2.protected               _varaiable         yes(covention only)
3.private                 __variable         No directly



'''

'''
Task: create a clas named as "BankAccount"
#Balance ---> private
#deosite
#Withdraw amount
#Check for balance
'''
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance   # private variable
    def deposit(self,amount):
        self.__balance += amount 
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient Balance!")

    def check_balance(self):
        print(f"Current Balance: {self.__balance}")


# Creating object
acc = BankAccount(5000)

acc.check_balance()
acc.deposit(2000)
acc.check_balance()
acc.withdraw(2000)
acc.check_balance()
acc.withdraw(1500)



class Student:
    def __init__(self):
        self.__marks=90

    #getter
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,value):
        if value >=0:
            self.__marks=value
        else:
            print("Invalid marks")


s1=Student()
print(s1.marks)
s1.marks=95
print(s1.marks)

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

    