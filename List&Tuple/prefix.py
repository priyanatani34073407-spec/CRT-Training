'''
prefix sum:one of the most important technique used to slove sub arry problems
1.first range sum queries
2.optimization 
3.sliding window's alternative
4.sub arry problems
5.competitive programming


what is prefix sum?
stores the cumulative sum of the elements from the beginning of the arry
to every index

arr = [a0,a1,a2,a3......]

then:
prefix[i]= arr[0]+arr[1]+arr[2]+.....arr[i]

'''
'''
#Example problem:
arr = [2,4,1,7,3]
       0 1 2 3 4
#find the sum from index 1 to 3


'''
arr=[2,4,1,7,3]
sum = 0
for i in range(1,4):
    if i in arr:
        sum += arr[i]
print(sum)

'''
prefix sum --->
find the sum of 1 to 3 indexies 
arr = [2,4,1,7,3]
       0 1 2 3 4 

calculate the prefix:

prefix[i]=prefix[i-1]+arr[i]

index            arr[i]            prefix[i]
 0                 2                  2
 1                 4                 2+4=6
 2                 1                 6+1=7
 3                 7                 7+7=14
 4                 3                 14+3=17


prefix[i]=[2,6,7,14,17]

prefix[0]=2   sum from 0 to 0 
prefix[1]=6   sum from 0 to 1 
prefix[2]=7   sum from 0 to 2 
prefix[3]=14  sum from 0 to 3 
prefix[4]=17  sum from 0 to 4 



prefix sum formula :
sum = prefix[R]-prefix[L-1]
special case:
if L==0
sum = prefix[R]

find sum from 1 to 3
R = 3
L = 1
sum = prefix[3]-prefix[0]
sum = 14-2=12
'''
#find the sum from 1 to 3
arr = [2,4,1,7,3]

prefix = [0]*len(arr)
prefix[0]=arr[0]
for i in range(1,len(arr)):#
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
R = 3
L = 1
if L == 0:
    sum = prefix[R]
else:
    sum = prefix[R]-prefix[L-1]
print(sum)

'''
Find the multiple range quries 
1-4 sum 
2-5
0-3
all quires in a single program


'''
arr = [2,4,1,7,3,9]
n = len(arr)
prefix = [0]*n
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
queries=[(1,4),(2,5),(0,3)]
for L, R in queries:
    if L == 0:
        sum = prefix[R]
    else:
        sum = prefix[R] - prefix[L-1]
    print(sum)








