'''
Decorators:
adds the extra functionality
without changing the original function 

Gift Wrapper:

Wrapper adds:
extra layer , beauty

decorator = wrapper around the function

#why decorator needed?
logging
authentication
timing
validation



if no decorators 
1.repeated code 
2.messy programs 

to avoid these two we use decorators

'''
def greet():
    print("Hello Students")

#In python -->function are treated like variables 
def greet():
    print("Hello Students")

x = greet
x()

#Nested function 
def outer():
    def inner():
        print("Inner side")
    inner()
outer()



#returning the function 
def outer():
    def inner():
        print("Inner side")
    return inner()
x = outer
x()
'''
outer() called 
     |
return the inner
     |
stored in x
|x() --> excutes inner

'''
#simple decorator
def decorator_function(original_function):
    def wrapper():

        print("Before function call")
        original_function()
        print("After function call")
    return wrapper
#original function :
def greet():
    print("Hello Students")

#Apply manually
decorated = decorator_function(greet)
decorated()


'''
greet 
  |
decorator_function()
  |
wrapped created 
  |
extra functionality is added 



'''
#short cut syntax
#specail symbol is @
@decorator_function
def greet():
    print("Hello Students")


#example:2
def smart_divide(func):
    def wrapper():
        print("checking before div")
        func()
        print("Diviion is completed")

    return wrapper
@smart_divide
def divide():
    print(10/2)

divide()


#Example-3
'''
def greet(name):
    print("hello",name)

greet() 
'''


def decorator_function(original_function):
    def wrapper(name):
        print("Before function call")
        original_function(name)
        print("After function call")
    return wrapper
def greet(name):
    print("hello",name)

greet("Gunasri")

#use args and kwargs to increses the gift numbers 
#Timer decorator
import time
def timer(func):
    def wrapper():
        start = time.time()

        func()

        end = time.time()
        print("Execution time",end-start)
    return wrapper
@timer
def test():
    for i in range(10000):
        pass

test()

#Example-2

def login_required(func):
    def wrapper():
        print("Checking the user login:")
        func()

    return wrapper

@login_required #login = login_required(dashboard)
def dashboard():
    print("Welcome to dashboard")

dashboard()