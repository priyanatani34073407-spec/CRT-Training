'''
Module:
a module is simply a python file containing code

why?
1.large file
2.hard to maintain
3.difficult to reuse

modules:
Reusability
Organization
Readability
Collaboration
'''
import calculator

print(calculator.add(1,2))
print(calculator.sub(19,18))

#Task: create a module named as gretting

import greeting

greet1 = greeting.greet()
print(greet1)

greet = greeting.greet2()
print(greet)

import math
print(math.sqrt(33))
print(math.factorial(5))

import random
print(random.choice("Gunasri"))



#all the attributes from
#from math import*
#from looping import new
#new.hello()

#collection 
#import datatime as dt
#print(dt.datatime.now)

'''
-----------------------------------------------------------------
s.no       |        module           |            Meaning
-----------------------------------------------------------------
  1        |       math              |        Mathematics
  2        |       random            |        Random Values
  3        |        



'''
#help("modules")
'''
package:
is a folder containing multiple modules

School/  ---> package
    Student.py
    teacher.py
    management.py

main.py ---> accessing from school import student 

__init__.py  
purpose:
       special type of file used to identify package 
       1.marks directory as package
       2.runs initialization code
       controls the import
       
       '''

#Importing from packages
#from school.tudent import show_student
#show_student()

#builtin method
import math
#round upward
print(math.ceil(5.2))

#floor()--->
print(math.floor(5.2))

#constant
print(math.pi)
print(math.e)

#Task:Area of circle
import math
r=2
pi=math.pi
circle=pi*r*r
print(circle)

#Random builtin methods
#used for random values 

import random

#randint()
print(random.randint(1,100))

#choice()
fruits = ["Apple","Banana","pineapple"]
print(random.choice(fruits))

#random()---> 0.0 to 1.0
print(random.random())

#shuffle()
cards=[1,2,3,4]
random.shuffle(cards)
print(cards)

#Task: Build the dice simulator
import math
print(random.randint(1,6))

#date?
import datetime
print(datetime.date.today())

#custom date
d = datetime.date(2026,6,18)
print(d)

#Buid the age calculator
import datetime
birth_year = 2005
current_year=datetime.date.today().year
print(current_year-birth_year)
