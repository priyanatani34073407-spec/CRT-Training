'''
Abstraction :
1.What is Abstraction?
Hiding the internal Implementation details
Showing the essential Features to the user
                          or
                How it does?
                But Not:
                How operation is working internally

----> Complexity is hidden from the user

Why we use abstraction?
1.It reduces the complexity
2.Improves the security 
3.Better Maintenance
4.Clear code
5.Standardization

#Abstarction in python 
python supports abs using:
abstract classes
abstract methods

#ABC Module
ABC --- Abstarct Base Class

Abstarct class 
Blueprint of a class
Cannot Create Objects directly

#defines basic common structure defines

abstract can have:
1.abs methods
2.normal method 

#Abs Method
Methods declared but:
    implemention not provided 

child class Must implement it 
Example:
vehicle

--> Start()
'''
'''
#ABC ---> Abstract Base Class 

from abc import ABC,abstractmethod

#Abstarct Class
class vehicle(ABC):
    #Abstarct method
    @abstractmethod
    def start(self):
        pass

c=vehicle()
'''


#ABC ---> Abstract Base Class 

from abc import ABC,abstractmethod

#Abstarct Class
class vehicle(ABC):
    #Abstarct method
    @abstractmethod
    def start(self):
        pass
class Car(vehicle):
    def start(self):
        print("Car started ")
c=Car()
c.start()


#Example
from abc import ABC,abstractmethod

class Animal(ABC):
    #Abstarct method
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Dog barks")
   
D=Dog()
D.sound()


#Multiple abstract methods
from abc import ABC,abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def area(self):
        print("Area Formula")

    def perimeter(self):
        print("Perimeter formula")

R=Rectangle()
R.area()
R.perimeter()
'''
class Animal(ABC):
    @abstractmethod
    def sound(self):
        print("Sleeping")

class Dog(Animal):
    def sound(self):
        print("Bank")

d1=Dog()
d1.sound()
d1.sleep()
'''

#Payment Systems:
#pay()
class PaymentGateway(ABC):
    @abstractmethod
    def pay(self):
        pass

class Phonepe(PaymentGateway):
    def pay(self):
        print("paid uing phonepe ")
class Paytm(PaymentGateway):
    def pay(self):
        print("Pais using Paythm")
p=Phonepe()
pt=Paytm()
p.pay()
pt.pay()

#Task:
#Create an abstract class payment gateway with twoabs method
#1.Pay
#2.refund
#create a child class implementation
#1.creditcardpy
#2.UPI pay 

class Paymentgateway(ABC):
    @abstractmethod
    def pay (self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
#child 1
class CreditCardPay(PaymentGateway):
    def pay(self,amount):
        print(f"pay{amount} using creditcard pay")
    def refund(self,amount):
        print(f"refund{amount} using creditcard pay")

class UpiPay(PaymentGateway):
    def pay(self,amount):
        print(f"pay{amount} using Upi pay")
    def refund(self,amount):
        print(f"refund{amount} using Upi pay")      
        
c1 = CreditCardPay()
c2=UpiPay()

c1.pay(5000)
c2.refund(6000)


'''
Create a abstract class employee
with abs method 
Calculate_salary()
Create :
Full time Employee
PartTimeEmployee

Rules:
Fulltimesalary:50000
parttimesalary=hours*500



'''
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return 50000
class PartTimeEmployee(Employee):
    def __init__(self,hour):
        self.hour = hour
    def calculate_salary(self):
        return self.hour * 500
    
f=FullTimeEmployee()
p=PartTimeEmployee(40)

print(f.calculate_salary())
print(p.calculate_salary())


'''

Food Delivery system :
Create a Abstract clas Restaurant
with methods:
prepare_food()
delivery_time()

create a child classess:
1.pizzashop
2.burgershop

display:
food preparation mesage
delivery time 
'''
class Restaurant(ABC):
    @abstractmethod
    def prepare_food(self):
        pass

    @abstractmethod
    def delivery_time(self):
        pass


class PizzaShop(Restaurant):
    def __init__(self, time):
        self.time = time

    def prepare_food(self):
        print("Food is prepared in the PizzaShop")

    def delivery_time(self):
        print(f"Food is delivered successfully in {self.time} minutes")


class BurgerShop(Restaurant):
    def __init__(self, time):
        self.time = time

    def prepare_food(self):
        print("Food is prepared in the BurgerShop")

    def delivery_time(self):
        print(f"Food is delivered successfully in {self.time} minutes")


pizza = PizzaShop(30)
burger = BurgerShop(20)

pizza.prepare_food()
pizza.delivery_time()

burger.prepare_food()
burger.delivery_time()
        

'''
Ride booking application
class --> Ride
method:
calculate_fare (distancce)
child classes:
1.BikeRide
2.CarRide
3.AutoRide


'''
class Ride(ABC):
    @abstractmethod
    def calculate_fare(self):
        pass
class BikeRide(Ride):
    def __init__(self, distance, rate_per_km=10):
        self.distance = distance
        self.rate_per_km = rate_per_km
    def calculate_fare(self):
        return self.distance * self.rate_per_km
class CarRide(Ride):
    def __init__(self,distance,rate_per_km=20):
        self.distance=distance
        self.rate_per_km=rate_per_km
    def calculate_fare(self):
        return self.distance*self.rate_per_km
class AutoRide(Ride):
    def __init__(self,distance,rate_per_km=15):
        self.distance=distance
        self.rate_per_km=rate_per_km
    def calculate_fare(self):
        return self.distance*self.rate_per_km
    

b=BikeRide(20)
c=CarRide(30)
a=AutoRide(10)

print(b.calculate_fare())
print(c.calculate_fare())
print(a.calculate_fare())


'''






#repr ---> offical object repreentation
#debugging
#development 
'''