'''
problem-3
find the length of longest continous subarry
that contains no repeating elements

example:
       0 1 2 3 4 5 6
input:[1,2,3,1,2,3,4]
output:4

example:substring
input:["abcabc]

keep adding elements untill the duplicate is found 
Brute force
i = 0
[1] = unique
[1,2] = unique
[1,2,3]= unique
[1,2,3,1]= dupilicate


    for j in range(i,n):
        if a[j] in unique_elements:
            break
        else:
            unique_elements.add(a[j])
    length = max(length,len(unique_elements))
print(length)
'''
n = int(input("Enter the no:"))
a = list(map(int,input("Enter the value:").split()))
length = 0
for i in range(n):
    unique_elements = set()
    for j in range(i,n):
        if a[j] in unique_elements:
            break
        else:
            unique_elements.add(a[j])
    length = max(length,j-i+1)
print(length)

#using sliding window
n = int(input())
a =list(map(int,input().split()))
left = 0
right = 0
length = 0
for i in range(n):
    seen = set()
    while a[right] in seen:
        seen.remove(a[left])
        left+=1
    seen.add(a[right])
    length = max(length,right-left+1)
print(length)

