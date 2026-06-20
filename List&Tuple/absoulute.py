'''
problem-25
find the absolute difference between first and last element in the list 
input:[10,25,-30,-40]
output:10-(-40)

'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
difference = abs(abs(a[0])- abs(a[-1]))
print(difference)

