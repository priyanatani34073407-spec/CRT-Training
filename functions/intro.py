'''
What is function?
Function is a block of resuable code.performs specific task 

Why functions?
1.Avoid the repetition
2.Improves readability
3.Easy to debug
4.Modular programming


#Function definition
def function_name(parameters):
    """Doc strings"""
    Statements
    return value


    def ---> keyword to define a function
    function_name ---> Identifiers or name of the function
    parameters ---> input to the function
    return value ---> output of the function
   
    
#Function calling:Executing the code 
function_name()

Function are            Two types
                         /    \
              Built IN func   user defined functions

Built in functions:which are already defined 
Example: print()
input()
sum()
mean()
max()

user defined functions: We will create our logic as per our requirements 


#parameter : variables paased during the function definition

types of arguments
1.positional arguments 
2.keyword arguments
3.default arguments
4.variable length arguments


Example:
def multiply(a,b):
    return a*b

call the function 
multiply(2,3)

2.Keyword arguments: we can pass the values in any order by mentioning the parameter name
Example:
def sub(a,b):
    return a-b
sub(b=5,a=10) #No order 

3.Default arguments: using when value is not provided for a parameter then default value will be taken
Example:

def student(name="Lucky"):
    print(f"student name is {name}")

student("Sai")


4.varaiable length arguments 

def total(*args):
    print(args)

#call the function
total(10,20,30,40)
'''
#Create a function
def hello():
    print("Hello, World")

#call the funct
hello()

#parameter : variables paased during the function definition

def add(a,b):#a,b are parameters 
    print(a+b)
#arguments = values passed during the function call
#calling the function
add(2,3) #2,3 --- arguments

'''
task:create a function to calculate 
simple interest using positional args 


def simple_interest(p,r,t): 
    return(p*r*t)/100
simple_interest(1000,5,2)
'''
def simple_interest(p,r,t): 
    print((p*r*t)/100)
'''
#task: call the simple interest function using keyword arguments


'''
def simple_interest(p,r,t): 
    print((p*r*t)/100)
simple_interest(p=1000,r=5,t=2)

#Default arguments:
def student(name="Lucky"):
    print(f"student name is {name}")

student("Shanmukha")

#student example with default argument
def student(name,branch="CSE"):
    print(f"student name is {name} and branch is {branch}")

student("Shanmukha")

'''
Taks:create a function to calculate the 
squares by default argument 


'''
def squares(num,power=2):
    print(num**power)
squares(5) 



#4.varaiable length arguments 
#Example:
def total(*args):
    print(args)
    print(sum(args))

#call the function
total(10,20,30,40)


'''
Task:
create a function to find sum of any number of values using variable length arguments
'''
def sum_of_numbers(*args):
    print(sum(args))
sum_of_numbers(10,20,30,40,50)

'''
#kwargs ---> keyword variable length  arguments
Example:
def student_details(**kwargs):
    print(kwargs)
student_details(name="Shanmukha",age=21,branch="CSE")
'''
def student_details(**kwargs):
    print(kwargs)
student_details(name="Shanmukha",age=21,branch="CSE")

#create a function to print employee details using kwargs
def employee_details(**kwargs):
    print(kwargs)
employee_details(name="Shanmukha",age="25",department="IT")

#write a functionn whwere variable and keyword arugements are used together
def details(*args,**kwargs):
    print(args,kwargs)
details(10,20,30,employee_name="Shanmukha",age="21",department="IT",salary=50000)

'''  
return statement: send the value back to the caller 
def add(a,b)
    return a+b
    
result = add(10,20)
print(result)


print                   |         return
display the output          end the value
cannot reuse                can reuse 

multiple return values:
example:
def calculator(a,b):
    return a+b,a-b,a*b,a/b

format: Tuple

s,ub,div,mult = calculate(20,30)
    
'''
'''
#create a function that return
#1.Min,2.max,3.avg of the number 
def calculator(a,b):
    return min(),max(),avg()
    '''

'''
#function doc strings

doc strings describes :
1.what function does:
2.parameter
3.return values

def add(a,b):
    """Thi function adds two numbers and return result"""
    return a+b
'''
'''
def add(a,b):
    """Thi function adds two numbers and return result"""
    return a+b
print(add.__doc__)
help(help(add))    
'''


'''
varaiable scope:
#1.local scope:
varaiable decalred inside the function 

def test():
    x = 100
    print(x)
test()
'''
def test():
    x = 100
    print(x)
test()


'''
#global scope: outside the function 
x = 200
def show():
    print(x)

show()



'''
x = 200
def show():
    print(x)

show()

'''
accessing the local variable outside the function

'''
x = 5
def update():
    global x
    x = x+5
update()
print(x)

#try without using global
'''
x = 5
def update():
    
    x = x+5
update()
print(x)
'''
'''
Task:
create  a function bank_transaction()
1.account holder(string)
2.balance
3.transaction_type(deposit/withdraw)
4.amount

use:
default arguments 
return statements
global
print updated  balance
'''

balance =50000

def  bank_transaction(account_holder,transaction_type,amount):
    global balance # to modify balance
    if transaction_type == "deposit":
        balance += amount
        print(f"{account_holder} deposited{amount}")
    elif transaction_type== "Withdraw":
        if amount <= balance:
            balance -= amount 
            print(f"{account_holder} withdraw{amount}")
        else:
            print(f"Insufficient balance for {account_holder}")
    else:
        print("Invalid tranaction type")

    print(f"Updated balance{balance}")
    return balance
bank_transaction("Natani Guna Sri","deposit",10000)