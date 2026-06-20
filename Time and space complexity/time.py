'''
Analogy:

You are given with 2 programs where it is generating the same output
 
How you will decide which program is efficient?
1.Faster program
2.Less memory
3.Efficient

#Algotheramic complexity==efficiency
Two types:
1.Time complexity:faster results in google(it uses page rank algorithm)
2.Space complexity:
                Mark-Zukerberg-->css 20kb
                    /          \
               A=19kb          B=18kb 
               10LPA            30LPA

        DAU===>200cr
        70 lakhs-20lakhs-->50 lakhs
        
Time complexity:It measures how the running time grows as the size of the input        

3-Techniques:
1.Stop Watch method
2.Counting the operations
3.Order of growth
'''
#stop watch method
import time 
start=time.time()
for i in range(1,11):
    print(i)
print(time.time()-start)    

'''
#problems in above technique:

1.differnt systems different time
2.different compilers and diff interpreters
3.background working apps effecting time
4.it depends internet/cpu/gpu performance

'''
# 2.Counting no of operations in your program
#not measures the time but counts the no of operations

#def c_to_f(c):
#return c*9/5+32

#mul=1
#div=1
#add=1  total--->3 operations
#Example:My sum

def mysum(x):
    total=0  #1 op(assign)
    for i in range(x+1):
        total=total+i # 2 0p(assign,+)
    return total    
#3.Order of growth
'''
1.Big Oh o():calculate the upper bound(worst time complexity)
2.Omega Notation:Best case complexity
3.Theta: avg case complexity
#Example linear search:
arr=[1,2,3,4,5,6,7]

arr[0]==target  #best case
arr[4]== target #avg case
arr[last]==target #worst case

Big Oh:worst time growth
Focus:
1.measuring the scalability
2.machine independent
3.focus on growth
4.ignores the hardware
Rules:
1.additive constants (remove)
    #1+2n--->2n
2.Multiplicative constants(remove)
    #2n--->n
    time complexity-->0(n)
a=10
b=20
c=a+b #constant time complexity    
for i in range(1,101):
    O(n)
for i in range(1,n+1):
    for j in range(i):
        print(i)    

#Equation:n^2=n+10-->n^2+n
for i in range(1,100)
    print(i)
    for j in range(1,50):
        print(j)
        
        
#practice:
1.n^2+10000n+3^1000
O(n^2)
2.logn(n)+n+4
O(n)
3.0.0001*n*log(n)+300n
O(nlog(n))
4.2n^30+3^n
O(3^n)

#complexity classes
1.Constant Time--->O(1)
_>same time always
arr=[10,20,30]
arr[i]
---->input increases and time stays constant
2.Linear time--->O(n)
for i in arr:
    print(i)
#grows along with input    
3.Quadratic time--->O(n^2)
nested loops

#outer loops runs n times and 
# inner loop runs n times with outerloops
4.logarithmic time-->O(log(n))
Best Exanple:

Binary search:
arr=[1,6,8,3,7,10]
arr=[1,3,6,7,8,10]

n/2==
#large input :smaller growth
#very efficient
5.linearithmic--->O(nlog(n))
#better than quadratic
#used in industry

6.exponential:---->O(2^n)
very slow and not much used
#Example:recursive fibonacii
dangerous for larger input

while n>1:
    n=n//2
    loop dividing with 2--->O(log(n))
    
#Space complexity:
Space complexity measures memory used by the algorithm
1.Input space
2.Auxiliary space
Example:
a = 10
b = 20

constant space--->O(1)

#Examples:
2.arr=[0]*n

linear space--->O(n)

    
'''