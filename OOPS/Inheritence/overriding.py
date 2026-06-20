'''
Method overriding : redifining a parent class method inside the child class 
-same methods name
-same parameters

child class method changes the behaviour of parent class method

speak()
principal.speak()

ex:
'''
class Animal:
    def sound(self):
        print("Animal Makes sound")
class Dog(Animal):
    def sound(self):
        print("dark barks")
d1 = Dog()
d1.sound()

#important rule : method name should be 
'''
Super():Super function 
it is used accessing parent class methodss

'''
class Parent:
    def show(self):
        print("parent method")
class child(Parent):
    def show(self):
        #call the parent method
        #super().show()
        print("child method")
class Grandchild(child):
    def show(self):
        super().show()
        #call the parent method
        super().show()
        print("Grandchild method")
p = Grandchild()
p.show()


#it is possible to override the constructor
class Parent:
    def __init__(self):
        super().__init__()
        print("parent constructor")
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("child constructor")
p = Child()


class Parent:
    def __init__(self,name):
        self.name = name
        print("parent constructor")
class Child(Parent):
    def __init__(self,name):
        super().__init__(name)
        print("child constructor")
p = Child("basheerun")
print(p.name)
'''
MRO : method resolution order : order in which python searches methods


'''
class A:
    def show(self):
        print("class A")
class B(A):
    pass
class C(A):
    pass
class D(B,C):
    pass
d1 = D()
d1.show()
print(D.mro())