#conditions
#


Year = int(input("Enter the year:"))

#Leap year condition

if (Year % 400 == 0) or (Year % 4 == 0 and Year % 100 != 0):
    #print the leap year
    print("Leap Year")
else:
    print("Not a leap year")