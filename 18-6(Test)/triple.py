'''
nums = [-1,0,1,2,-1,-4]
         i L         R
nums.sort()
nums=[-4,-1,-1,0,1,2] left = i+1
       0  1  2 3 4 5
       i  L        R
result= -1 0 1
        -1 -1 2
Two pointers approch
iteration:1
nums[i] = -4
left = -1
right = 2

total = nums[i]+left+right
        -4+(-1)+2=-3
    sum <0



'''
n=int(input())
nums=list(map(int,input().split()))
nums.sort()
for i in range(n-2):
    #skip the duplicate elements 
    if i >0 and nums[i]==nums[i-1]:
        continue
    left = i+1
    right=n-1
    while left < right :
        total=nums[i]+nums[left]+nums[right]
        if total == 0:
            print(nums[i],nums[left],nums[right])
            left+=1
            right-=1
            #skip the duplicates 
            while left <right and nums[left] == nums[left-1]:
                left += 1

            while left <right == nums[right]== nums[right+1]:
        elif total<0:
            left+=1
        else:
            right-=1