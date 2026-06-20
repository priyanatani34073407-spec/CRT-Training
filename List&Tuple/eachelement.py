
'''
general: 123 ---> 1+2+3=6

'''
from unittest import result


n=int(input())
sum = 0
while n > 0:    
    sum += n % 10
    n //= 10                        
print(sum)




'''
problem:15
find the sum of  the digits of each digit of a elements in a list
example:
input: a=[10,20,30,44]
        1+0=1,2+0=2
output: [1,2,3,8]
//,% are used
'''
a=int(input())
n=list(map(int,input().split()))

for i in n:
    temp = i
    sum = 0
    while temp > 0:
        sum += temp % 10
        temp //= 10
    print(sum)
    
