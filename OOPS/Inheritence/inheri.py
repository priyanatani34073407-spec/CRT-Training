'''
Inheritance :
What is inheritance?
it is a mechanism where one class aquires properties  and methods of another class
                or
one class reuses the features of another class

SIMPLE UNDERSTANDING :
a child class can
ise variable  use method  of parent class without rewriting the code again

EXAMPLe: Vehicals
car,bike,bus


All vehicals have
start(),stop()
no need to write repeated code

write code once
|
use num of items


WHY WE USE AND ADVANTAGES :
1.codereusability
2.reducing code duplication
3.better organaization
4.Easy maintanance


Terms:
parent : base or super class
child : class or derived class
parent
|
child


'''
#syntax :
class parent:
    pass
class child(parent):
    pass

#basic example :
class Animal:
    def eat(self):
        print("Animal is eating")
#child class
class Dog(Animal):
    pass
d1 = Dog()
d1.eat()
'''
Dog class does not contain eat()
            |
    python searches in animal
            |
    method is found and executed
    
'''
#NO INHERITANCE:
class Dog:
    def eat(self):
        print("eating")

class Cat:
    def eat(self):
        print("eating")

#WITH INHERITANCE:
class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    pass
class Cat(Animal):
    pass

c1 = Cat()
c1.eat()

#accessing the parent  variable
class Person:
    def __init__(self):
        self.name = "Glory"
class Student(Person):
    pass
s1 = Student()
print(s1.name)


# TYPES OF INHERITANCE:
'''
1.single inheritance
2.multiple inheritance
3.multi level inheritance
4.hierarichal inheritance
5.hybrid inheritance


'''
#1.SINGLE INHERITANCE:
'''
one child class inheritance from one parent class
parent
|
child
'''
#example for single inheritance:
class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("it is barking")
D = Dog()
D.eat()
D.bark()

# 2.multiple inheritance
'''
2. multiple Inheritance
from multiple parents
parent 1      parent 2
     \         /
        child

'''

#example:
class Father:
    def money(self):
        print("Fathers money")
class Mother:
    def gold(self):
        print("Mother's gold")
class Child(Father,Mother):
    pass
c1 = Child()
c1.money()
c1.gold()


#multi level inheritance:
'''
inheritance chain of multi levels
grandparent
|
parent
|
child



'''
'''
class Grandparent:
    def house(self):
        print("Grand Parents House")
class Parent(Grandparent):
    def car(self):
        print("Parents car")
class Child(Parent):
    def bike(self):
        print("child's Bike")
c1 = Child()
c1.house()
c1.car()
c1.bike()
'''

#4.Hierarichal Inheritance:
'''multiple child classes inherit from one parent
    parent
    /   \
child1  child2
'''
class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Barking")
class Cat(Animal):
    def meow(self):
        print()   
c1 = Cat()
c1.eat()
# 5.HYBRID INHERITANCE:
'''
two are more inheritance types:
multi level and hierarichal


'''
#example :
class A:
    def Show_a(self):
        print("class A")
class B(A):
    def Show_b(self):
        print("class b")
class C(A):
    def Show_c(self):
        print("class c")
class D(B,C):
    def Show_d(self):
        print("class d")
d1 = D()
d1.Show_a()
d1.Show_b()
d1.Show_c()
d1.Show_d()
#check the nheritance
class Animal:
    pass
class dog(Animal):
    pass
c1 = dog()
print(issubclass(dog,Animal))
print(isinstance(c1,dog))

class Parent:
    def __init__(self):
        print("constructor called")
class Child(Parent):
    pass
c1 = Child()