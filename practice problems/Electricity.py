#problem statement:

#calculate the electricity bill uing the condition:
#1.First 100 units ---> 5/units
#2.next 100 units ---> 7/units
#3. above 200 units --> 10/units

#Take the units as input
units = int(input("Enter the units:"))

if units <= 100:
    #Bill for the first 100 units
    bill= units * 5

elif units <= 200:

    #First 100 units will be 5/units
    #next 100 units will be 7 units
    bill = (100 * 5) + (units - 100) * 7

else:
    #first 100 units -- 5
    #next 100 units -- 7
    # above 200 units --- 10
    bill = (100*5) + (100*7) + ((units - 200)*10)


#Display the whole bill
print("Final bill:",bill)

