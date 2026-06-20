'''





#Two sum problems

arr = [1,5,7,-1,5,1]
target = 6

# 1+5 = 6 pair(1,5)
# 7+(-1)= 6 pair(-1,7)
# 5+1 = 6 pair(5,1)

#count(pairs)2
#slove the problem with two pointers approch
'''
n = int(input())
a = list(map(int,input().split()))
k = int(input())

a.sort()
left = 0
right = n -1
unique_pairs = set()

while left < right:
    current_sum = a[left]+a[right]

    if current_sum == k:
        unique_pairs.add((a[left],a[right]))

        left = left+1
        right = right-1
    elif current_sum < k:
        left = left + 1

    else:
        right = right - 1
print(unique_pairs)      
print(len(unique_pairs))
