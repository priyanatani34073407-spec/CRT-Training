'''
Kadane's algorithm:max sub arry problems
arr = [2,-1,3,-2,4]
find the contigious sun arry with max sum
subarry :[-1,3,-2]-->right one
         [2,3] ----->Invalid
subarrys           sum
[2]                 2
[2,-1]              1
[2,-1,3]            4
[2,-1,3,-2]         2
[2,-1,3,-2,4]       6


i = 1

'''
'''
kadane's algorithm Main idea:

kadane's algorithm : max sub arrays problems
a = [2,-1,3,-2,4]
find the contigious sub array with max sum


subarrays           sum
[2]                   2
[2,-1]                1
[2,-1,3,]             4
[2,-1,3,-2]            2
[2,-1,3,-2,4]           6

kadane's algorithm main idea 
at every element we decide:
two choices:
1. continue the previous subarray
                (or)
2. start a new subarray
current_sum = -5
next_element = 10
-5+10 = 5 #discarding the previous (-ve)
next = 10

 # example 
 arr = [2,-1,3,-2,4]
 current_sum = 2
 max_sum = 2
 
 index:1
 -1 
 choice-1: extend the array 
   2+(-1) = 1
 choice-2: start a new array
 -1 
 index : 2
 
current_sum formula = max(a[i],current_sum+arr[i])
max_sum = max(max_sum,current_sum)


'''
arr = [2,-1,3,-2,4]
current_sum = arr[0]
max_sum = arr[0]
for i in range(1,len(arr)):
    current_sum=max(arr[i],current_sum+arr[i])
    max_sum=max(max_sum,current_sum)
print(max_sum)
'''
problem:maximum winning streak

A cricket player gains or loss
points in each match 

positive -->  won points
negative -->  lost points

the coach wants to find the longest continuous
winning streak with maximum performance .

but instead of returing the sum,
return the:

OUTPUT:
Maximum score = 8
start index =1
End index = 3


'''
arr = [2,4,-1,5,-3,2]
current_sum = arr[0]
max_sum = arr[0]
start = 0
end = 0
temp_start = 0
for i in range(1,len(arr)):
    if arr[i]>current_sum+arr[i]:
        current_sum=arr[i]
        temp_start = i
    else:
        current_sum+=arr[i]
    if current_sum>max_sum:
        max_sum=current_sum
        start = temp_start
        end = i
print(max_sum)
print(start)
print(end)
print(arr[start:end+1])


'''
problem-5
maximum product subarray using kadane's algorithm
input:arr=[2,3,-2,4]
output:6
subarrays           product
[2]                   2
[2,3]                6
[2,3,-2]             -12
[2,3,-2,4]           -48
[3]                   3
[3,-2]                -6
[3,-2,4]             -24
[-2]                  -2
[-2,4]               -8
[4]                   4

print the index of startig and ending of the subarray with max product
output: 
Maximum product = 6
start index = 0
end index = 1



'''
arr=[2,3,-2,4]
current_product = arr[0]    
max_product = arr[0]
start = 0
end = 0                           
temp_start = 0
for i in range(1,len(arr)):
    if arr[i]>current_product*arr[i]:
        current_product=arr[i]
        temp_start = i
    else:
        current_product*=arr[i]
    if current_product>max_product:
        max_product=current_product
        start = temp_start
        end = i
print(max_product)
print(start)
print(end)
print(arr[start:end+1])
