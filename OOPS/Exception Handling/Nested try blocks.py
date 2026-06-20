#Nested try blocks
try:
    print("outer try")
    try:
        num=int(input("Enter the number:"))
        print(10/num)
    except ZeroDivisionError as e:
        print("Error:",e)
except:
    print("outer Exception")

#raise : used to manually
#generate exception
age = int(input("Enter the age:"))
if age <18:
    raise ValueError("Age should be 18 or greater")
print("Eligiable")

#Why custom exceptions:

class MyException(Exception):
    pass

#Bank application:
class InsufficientBalance(Exception):
    pass
balance = 5000
withdraw=int(input("Enter the amount:"))
if withdraw > balance:
    raise InsufficientBalance("No Enough Balance")
print("Withdraw successfull")


#Task: Write a custome exception on own 

class NoNonVeg(Exception):
    pass
Day = "Saturday"
a=input() 
if a == Day :
    raise NoNonVeg("No Non veg on saturday")
print("You can eat Nonveg not an issue")
#Exceptions with oops concepts
#Exception are mostly used with methods
class Student:
    def __init__(self,marks):
        self.marks=marks
    def calculate_result(self):
        try:
            average=sum(self.marks)/len(self.marks)        
            print(average)
        except ZeroDivisionError as e:
            print("Error:",e)
s1=Student[()]
s1.calculator_result()

#Login System
class LoginSystem:
    def login(self,username,password):
        try:
            if username != "admin":
                raise ValueError("Invalid username")
            if password != "admin123":
                raise ValueError("Invalid Password")
            print("Login Succesfull")
        except ValueError as e:
            print("error:",e)

#Generic Exception:
try:
    print(10/0)
except Exception as e:
    print(e)


'''
Accept account balance
ad withdraw amount:
Raise the Exception if:
1.withdrawl amount is -ve
2.withdrawl amount exceeds balance
3.withdrawl amounr exceeds daily limit of 25000
4.Display remaining balance if the transaction succesfull 
'''
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        try:
            if amount < 0:
                raise ValueError("Withdrawal amount cannot be negative.")
            if amount > 25000:
                raise ValueError("Withdrawal amount exceeds daily limit of ₹25,000.")
            if amount > self.balance:
                raise ValueError("Insufficient balance.")
            self.balance -= amount
            print("Transaction Successful")
            print("Remaining Balance:", self.balance)
        except ValueError as e:
            print("Error:", e)
balance = int(input("Enter Account Balance: "))
account = BankAccount(balance)
amount = int(input("Enter Withdrawal Amount: "))
account.withdraw(amount)
