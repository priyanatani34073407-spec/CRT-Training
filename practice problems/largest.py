#largest of 4 numbers:
#1.logical operators and conditionals

#Taking input from user
a= int(input("Enter the first number"))
b= int(input("Enter the second number"))
c= int(input("Enter the third number"))
d= int(input("Enter the fourth number"))


if a >= b and a >= c and a >= d:
    print("a is largest")
elif b>= c and b >=a and b>=d:
    print("b i a largest ")
elif c >= a and c >= b and c >= d:
    print("c is largest")
else:
    print("d is largest")


'''
START

Input a , b, c ,d

If a is greater
    Display a 
else if b is greatest
    Diplay b
else if c is largest
    Display c
else
    Display d

END

'''

#Truthly or falsy statement 
if 0:
    print("hello")

#It will not excute

#Short circuit evaluation

if True or 10/0:
    print("safe")

#No -error and prints safe

if True:
    print("Hello")


 


    
    


