'''
problem:19
find the differnece between largest and smallest number in a list 

'''
n=int(input("Enter the number of elements:"))
a=list(map(int,input("Enter the numbers:").split()))
largest = a[0]
smallest = a[0] 
for i in a:
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i
difference = largest - smallest
print("The difference between the largest and smallest number is:",difference)