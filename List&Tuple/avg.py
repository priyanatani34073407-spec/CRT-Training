'''
problem:14
find the average of the numbers in a list
note: take the input from the user in a list 
'''
n=int(input("Enter the number of elements:"))
a=list(map(int,input("Enter the numbers:").split()))
total = 0
for i in a:
    total= total+i
average = total/n
print("The average is:",average)
