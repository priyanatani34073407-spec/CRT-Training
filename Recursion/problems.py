
'''
problem:7
Find the largest element in an array using recursion
input:[3,9,2,15,7]
output:15
main idea:
compare current element with max of remaining array
'''
def largest(arr,n):
    if n == 1:
        return arr[0]
    return max(arr[n-1],largest(arr,n-1))
arr=[3,9,2,15,7]
print(largest(arr,len(arr)))



'''
Problem:8
Check if the array is sorted or not
input:[1,2,3,4,5]
output:True
Another Example:
input:[1,5,3,4]
output:5>3 False(Array is not sorted)

'''
def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True 
arr = [1, 2, 3, 4, 5]
print(is_sorted(arr))


arr=[1,5,3,4]
def is_sorted(arr,n):
    if n==1:
        return True
    return arr[n-1]>=arr[n-2] and is_sorted(arr,n-1)
print(is_sorted(arr,len(arr)))
      
arr=[1,5,7,9]
def is_sorted(arr,index=0):
    if index==len(arr)-1:
        return True
    if arr[index]>arr[index+1]:
        return False
    return is_sorted(arr,index+1)
print(is_sorted(arr,index=+1))
