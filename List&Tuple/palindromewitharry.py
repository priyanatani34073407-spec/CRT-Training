'''
problem :33
check an arry is palindrome
using two pointers 


'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
left = 0
right = n-1
palindrome = True
while left < right:
    if a[left] != a[right]:
        palindrome = False
        break
    left += 1
    right -= 1
if palindrome:
    print(palindrome)
else:
    print("not a palindrome")
