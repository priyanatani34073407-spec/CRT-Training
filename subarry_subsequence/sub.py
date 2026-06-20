'''

sub arrray : it should have a continuity
derived from continuous part 
[1]
[1,4] wrong
[4,5,6]----> yes 
# sub sequence : where the elements are skipped and doesnt have a continuity
select any elements 

concept            subarray           subsequence

continuity           yes                   no
skipping allowed      no                    yes
derived order        continuous              sel

ex : [1,2,4,5,6,7,9,11]
subarray: [1,2,4]
subarray: [4,5,6,7]

subsequence:[1,2,4,5]

'''
'''
problem:
arr = [2,1,5,1,3,2]
k = 3

1.2 1 5 ---> 8
  0 1 2
2.1 5 1 ---> 7
  1 2 3
3.5 1 3 ---> 9
  2 3 4
4.1 3 2 ---> 6
  3 4 5

max_sum = 9 

'''
n = int(input())
a=list(map(int,input("Enter the value:").split()))  
k = int(input("Enter the value of k:"))
max_sum = 0
for i in range(n-k+1):
    sum = 0
    for j in range(i,i+k):
        sum += a[j]
    print(sum)

    if sum>max_sum:
        max_sum = sum
print(max_sum)



'''
#sliding window approch
arr=[2,1,5,1,3,2]

2+1+5=8
1+5+1=7
5+1+3=9
1+3+2=6

Window = 1
2 1 5  = 8
outgoing = 2
incoming = 1

next_window = 8-2+1 = 7
            = previous_sum(-outgoing)+incoming 
            
window = 2
1 5 1 = 7
outhoing element = 


brute force      vs      sliding window 
2+1+5                 windows_sum = previous_sum(-outgoing)+incoming  
'''
'''
n = int(input())
a = list(map(int,input().split()))
k = int(input("Enter the value:"))

#first window
window_sum =sum(a[:k])
max_sum = window_sum
for i in range(k,n):
    window_sum = window_sum-a[i-k]+a[i]#windows_sum = previous_sum(-outgoing)+incoming

    if window_sum>max_sum:
        max_sum = window_sum
print(max_sum)

'''

'''
#problem: subarray

find the first continuous subarray
whose sum equals to the target 
arr = [1,4,20,3,10,5]
target = 33

output = [20,3,10]

constarins: continous subarry
1.element should be adjacent
2.elements should be not be skipped 

'''
n = int(input())
a = list(map(int,input().split()))
target = int(input())
found = False #found is a flag variable
max_sum = 0
for i in range(n):
    current_sum=0
    for j in range(i,n):
        current_sum+=a[j]    
        if current_sum == target:  
            print(a[i:j+1]) 
            found = True
            break
    if found :
        break
if not found:
    print("No subarry found")


#sliding window approch
'''
     0 1  2 3  4 5
a = [1,4,20,3,10,5]
          L
               R
          
'''

n = int(input())
a = list(map(int,input().split()))
target = int(input())
left = 0
right = 0
current_sum=0
for right in range(n):
    current_sum = current_sum+(a[right])
    while current_sum>target:
        current_sum = current_sum - a[left]
        left = left + 1
    if current_sum==target:
        print(a[left:right+1]) 
        break
















