'''
product of all the elements in the list


'''
n=int(input("Enter the number of elements:"))
a=list(map(int,input("Enter the numbers:").split()))
product =1
for i in a:
    product *= i
print(product)