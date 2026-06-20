'''
problem:34
move all zeros to end of the list
input: 1 0 4 -2 0
output: 1 4 -2 0 0      
Note: two pointers approch

'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
left = 0
right = n-1
while left < right:
    if a[left] == 0 and a[right] != 0:
        a[left],a[right] = a[right],a[left]
        left += 1
        right -= 1
    elif a[left] != 0:
        left += 1
    else:
        right -= 1
print(*a)