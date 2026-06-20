'''
rotate list by k positions
given a list and k integer , rotate the 
list to the left by k position 
example:
input:[1,2,3,4,5]
k = 2
output:[3,4,5,1,2]

'''
'''
n = int(input("Enter the number of elements: "))
a = list(map(int, input("Enter the elements: ").split()))
k = int(input("Enter the number of positions to rotate: "))
k = k % n  
rotated = a[-k:] + a[:-k]
print(rotated)
'''
#or
n = int(input("Enter the number of elements: "))
a = list(map(int, input("Enter the elements: ").split()))
k = int(input("Enter the number of positions to rotate: "))
k = k % n 
for i in range(k+1):
    first = a.pop(0)

    a.append(first)

print(*a)


