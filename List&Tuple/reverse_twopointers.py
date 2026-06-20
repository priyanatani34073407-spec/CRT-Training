'''
problem:32 
reverse a list 
Note: two pointers approch

'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
left = 0
right = n-1
while left<right:
    a[left],a[right]= a[right],a[left]
    left += 1
    right -= 1
print(*a)