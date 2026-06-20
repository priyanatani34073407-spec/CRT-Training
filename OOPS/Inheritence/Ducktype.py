'''
DUCK TYPING in python:
python focuses on behaviour not object type

'''
class Duck:
    def sound(self):
        print("Quack")
class Dog():
    def Bark(self):
        print("Dog will Bark")
def make_sound(obj):
    obj.sound()
d1 = Duck()
d2 = Dog()
make_sound(d1)
make_sound(d2)