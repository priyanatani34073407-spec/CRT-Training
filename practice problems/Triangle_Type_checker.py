#problem statement 

#take 3 sides from user and check 
#whether triangle is
#1.Isosceles ---> two sides are equal
#2.Equilateral ---> all sides are equal
#3.Scalene  ---> 3 different sides

x = int(input("Enter the number:"))
y= int(input("Enter the second number:"))
z = int(input("Enter the third number:"))

if x == y == z:
    print("Equilateral triangle")
elif x == y != z:
    print("Isosceles trinagle")
else:
    print("Scelen triangle")
    