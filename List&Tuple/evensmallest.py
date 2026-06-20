'''
find the smallest even number in a list

travere the list ---> check even condition
track the smallest even number
'''
n = int(input("Enter the number of elements:"))
a = list(map(int,input("Enter the numbers:").split()))
smallest = None
for i in a:
    if i%2==0:
        if smallest is None or i<smallest:
            smallest = i
if smallest is not None:
    print("The smallest even number is:",smallest)