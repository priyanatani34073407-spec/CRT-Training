'''
Two pointers:
one pointer is start:
one pointer is end:

operations:
1.swapping
2.moves towards the center

arr =[1,2,3,5,7,10,11,15]
            L R
    L<R #L should be always less than R

Example:
sum of the any two digits should be equal to target
target = 15 
arr = [1,2,3,5,7,10,15]

1+2 ---> 3
1+3 ---> 4
1+5 ---> 6
1+7 ---> 8
1+10---> 11
1+11---> 12
1+15---> 16.........and so on 
'''

arr = [1,2,3,5,7,10,15]
target = 15
n = len(arr)
for i in range(n):
    for j in range(i+1,n):
        if arr[i] + arr[j] == target:
            print("Pair found:",arr[i], arr[j])

#or


n = int(input())
a = list(map(int,input("enter the numbers:").split()))
target = int(input("enter the target: "))
a.sort() 
left = 0
right = n - 1
while left < right:
    current_sum = a[left] + a[right]
    if current_sum == target:
        print("Pair is found",a[left], a[right])
        break
        left += 1
        right -= 1
    elif current_sum < target:
        left += 1
    else:
        right -= 1
print("no pairs found",a[left], a[right])





