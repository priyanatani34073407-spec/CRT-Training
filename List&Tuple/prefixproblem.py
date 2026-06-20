'''
problem-3
Find the equilibrium index using prefix sum

arr=[1,3,5,2,2]

Left sum =1+3=4
Right sum = 2+2=4

Left sum == Right sum          
print equilibrium  index


'''
arr=[1,3,5,2,2]
n = len(arr)
prefix = [0]*n
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
    sum = prefix[-1]
print(prefix)
print(sum)
for i in range(n):
    if i == 0:
        left_sum=0
    else:
        left_sum=prefix[i]-arr[i]
    right_sum=sum-prefix[i]
    if left_sum==right_sum:
        print("Equlibrium index=",i)

