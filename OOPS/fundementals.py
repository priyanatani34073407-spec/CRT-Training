'''
OOPS:Object Oriented Programming (paradigam)

programs are organized using objects
object contains:
1.Data(varaiables)
2.Behaviour(functions/methods)

OOP not only focuses on functions but also real 
world entities

car --> object 
student --> object 

Each object here:
will have the properties and actions 
               |              |
               variables  methods

Earlier the programming was written without OOPS

1.Difficult to manage the large level projects 
2.code duplication
3.less security
4.Difficult Maintenanace

OOPS slove the above problems:
1.classes
2.Objects
3.Encapusulation (for security)
4.Inheritance    (for reusability of code )
5.Abstraction    (for Hidding the implementation)
6.Polymorphism
'''
#procedural programming 
name = "Ramya"
marks=30
def display():
    print(name,marks)

display()

#OOP Approch 
class Student:

    def __init__(self,name,marks):
        self.name=name 
        self.marks=marks

    def display(self):
        print(self.name,self.marks)

s1 = Student("Guna Sri",90)
s1.display()     

#data + functions ----> 
'''
advantages of OOPS
1.Code reuasability
2.Better organization - modular and structure 
3.security --> Encapsulation
4.Easy Maintenance:update, debug
5.Real world modelling
6.scalability : large applications


'''


'''
class:Blueprint of an object 
collection of var,methods??

Blue print :
can be used to build many houses 

'''
class ClassName:
    pass

'''
class:Keyword creates class
classname: identifiers
pass:empty block 

'''
#object : Instance of a class
#             or
#Actual memory representation of a class 

class Student:
    pass

#Create an object 
obj = Student()
print(obj)



#obj ---> instance name(object)
#Student--> class name


class Car:
    brand="Audi"
    #Method
    #self:Refers to current objects
    def start(self):
        print("Car started")
#create the objects
#Both objects has different memory location
c1=Car()
c2=Car()
c1.start() #(.dot)operator is ued to acces /call the variabaleinside the class
c2.start()
print(c1.brand) #object searches for the brand inside the class


#Task:Create a class named as employee
#create two var company name and name_employee
#create two method to acces name and company name 
#create two objects and access var and methods

class Employee:
    Employee_name="Gunasri"
    company_name="Google"
    #create two methods 
    def dispaly(self):
        print("Hello",self.name)
    def start(self):
        print("Hello",self.company)

e1=Employee()
e2=Employee()
print(e1.company_name)
print(e1.Employee_name)

'''
constructor: __init__()
special method
automatically called when object is created 

used:initializing the object data 

'''
class student:
    def __init__(self):#constructor
        print("Constructor is called")
s1=student()


'''
Student()
    |
object created
    |
__init__ automatically called
    

If no constructor 
manually asign the value

If yes 
Automatic intilization
'''
#If no constructor 
#manually asign the value

class Student():
    pass

s1 =Student()
s1.name="Gunasri"
s1.branch="AI"

#Example with constructor
class Student():

    def __init__(self):
        self.name="Guna Sri"
        self.age=21
        self.branch="AI"

obj1 = Student()

print(obj1.name)
print(obj1.age)
print(obj1.branch)

'''
self refers to ---> current object(obj1)
self--->obj1
'''
#Constructor with parameters
class Student:
    #constructor
    def __init__(self,name,age):
        self.name=name
        self.age=age

obj2 = Student("Guna sri",21)
print(obj2.name)
print(obj2.age)
'''
self --> obj2
name:"Guna Sri"
age:21

obj2________
name = "Guna Sri"
age = 21


step by step
1.object memory allocated 
2.__init__ is called automatically
3.self points to object 
4.variables initialized 
5.object returned 
'''
'''
#default constuctor

clas Test:
def __init__(self):
    print("Default contstrctor)
t=test()

parametrized constructor

class Test:
    def __init__(self,x):
        self.x=100
t=test()


constructor                    |              normal method
Automatically called                         Manully call it
Name fixed: __init__                          Any name
used for  initilization                      ued for operations 
Excutes during object craetion             Excuted when called

self---> self is a convention not a keyword
'''
class Student:
    def __init__(self):
        print("constructor")
    #Normal Method 
    def display(self):
        print("Normal method")
c1=Student() 
c1.display()  

'''
Instance Varaibles:
Variables that belong to an object 
separate copy created for every object 

They Store:
    object -- specific data 
---------------------------------------------------------------------------
    student          |   Name           | Marks |
---------------------------------------------------------------------------
       s1            |    Manish        |   98  |
       s2            |    Rajesh        |   99  |
----------------------------------------------------------------------------
Each obj stores it sown data
'''
class Student:
    def __init__(self,name,marks):
        #Instance variables 
        self.name=name
        self.marks=marks

s1=Student("Manish",98)
s2=Student("Rajesh",99)

print(s1.marks)
print(s2.marks)
'''
s1 object
-------
name ="Manish"
marks=98


s2 object
----------
name ="Rajesh"
marks=99

objects don't share instance variables 
'''
#Instance Methods 
class Student:
    def __init__(self,name,marks):
        #Instance variables 
        self.name=name
        self.marks=marks

    #Instance method
    def display(self):
        print(self.name)
        print(self.marks)

s1=Student("Rajesh",99)
s1.display()
'''
  s1.display()

Student.display(self)
        |
self --->s1      
        
'''

#Dynamic object propertie
#adding the variable dynamically

class Student:
    pass
s1=student()
s1.name="guna"
s1.age=21
print(s1.name)

'''
class variable:

'''
class Student:
    #class variable
    college_name = "city"
    def __init__(self,branch):
        #instance variable
        self.branch=branch #X Local variable 
        #wont creates object data

        #normal method 
    def display(self):
        print(self.college_name)

s1=Student("CAI")
s2=Student("CSD")
print(s2.college_name)
print(s1.college_name)

'''
self:refers to current object 
            or
refernce variable pointing to the current object
'''

class Student:
    def display(self):
        print("Hello")
s1=Student()
s1.display()
'''
s1.display()
     |
Student.display(s1)
     |
self-s1(self points to s1)

'''
class Student:
    def show(self):
        print(self)

s1=Student()
s2=Student()
print(s1)
print(s2)
s1.show()

'''
        student class
        -------------
        College =CITY #stored in class memory 
        -------------
         |    |
         s1   s2

class Employee:
    company="Google"
    def display(self):
        print(self.company)

e=Employee()
Two ways access:
print(e.company)

#without using object 
print(Employee.company)

'''
'''
#Class Methods:for accessing class variables we use class methods(or)
work with class variables 
operate on class level data 

@classmethod--- decorator
'''
#Basic example for class method 
class student:
    college="CITY"
    
    @classmethod
    def show_college(cls):
        print(cls.college)

student.show_college()

'''
@classmethod
It is a decorator which tells python:
This method belongs to class not object 

self ---> current object
cls ----> current class


'''
#Task:Create a cls named as employee
#Create one class var
#use @classmethod to apply
#on method company_name
#print the company name 
#using multiple objects 

class Employee:
    company="TCS"

    @classmethod
    def show_company(cls):
        print(cls.company)

e1=Employee()
e1.show_company()
e2=Employee()
e2.show_company()
e3=Employee()
e3.show_company()

e1.company
e2.company
e3.company
#changing the company name 
class Employee:
    company="TCS"

    @classmethod
    def change_company(cls,new_name):
        cls.company=new_name

#using class
Employee.change_company("Google")
print(Employee.company)


#using object

e1 = Employee()
e2 = Employee()

e1.change_company("Microsoft")
e2.change_company("Amazon")

print(e1.company)
print(e2.company)

'''
difference between instance method and class method
---------------------------------------------------------------------------
instance method             |         class method
---------------------------------------------------------------------------
worksn on the object data   |          works on class data
uses self                   |          uses cls
need object                 |          directly use class
access the intance variable |          access class variables
---------------------------------------------------------------------------
'''
'''
# instance method: refers object 
def instance_method(self):
    print("Instance method")
#class method : referes class
@classmethod
def class_method(cls):
    print("class method")
'''
'''
Static method:
dos not uses:object,class
They are:
utility/helper methods
not uses :
self,cls-->
ex:
add()
multiply()

@staticmethod----> decorator 
'''
class Calculator:
    @staticmethod #helper method
    def add(a,b):
        return a+b
print(Calculator.add(10,20))
#independent method 
#logically belongs to class but 
#no data required from class
class Message:
    @staticmethod
    def greet():
        print("Hello Students")
print(Message.greet())



#Task: create a class named as student 
#Create constructor 
#class variables
#Instance variables 
#Instance method 
#class method 
#static method 



class Student:
    # Class Variable
    company_name = "TCS"
    # Constructor
    def __init__(self, name, salary):
        # Instance Variables
        self.name = name
        self.salary = salary
    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
    # Class Method
    @classmethod
    def show_company_name(cls):
        print(" company_Name:", cls.company_name)
    #Static Method 
    @staticmethod
    def greet():
        print("Welcome to Company")

# Objects
s1 = Student("Guna", 50000)
s2 = Student("Priya", 90000)


# Instance Method
s1.display()
print()

# Class Method
Student.show_company_name()
print()

# Static Method
Student.greet()



































    





