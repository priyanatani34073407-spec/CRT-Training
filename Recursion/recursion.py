'''
Recursion:
It is a programming technique where a function calls it self
to solve smaller versions of same problem

Function -->calls it self-->again-->again
1.Base case
condition where the recursion stops


2.recursive case
function calls it self with a smaller input


'''
#Base condition:
def hello(n):
    if n==0:
        return
    print("hello")
    #recursive call
    hello(n-1)
hello(5)

'''
Call stack:LIFO(last in first out)
stores function calls in memory
Every function call:
gets added to stack
removed after completion
def fun1():
    print("fun1")
    fun2()
def fun2():
    print("fun2")
    
'''
def count(n):
    if n==0:
        return
    print("before:",n)
    count(n-1)
    print("after:",n)
count(5)
'''
added in stack and removed from stack if work is done
   count(0)  #base condition #pop
|  count(1)   |
|  count(2)   |
|  count(3)   |   
|  count(4)   |
|  count(5)   |
 fact(5)=fact(n-1)*n
        =fact(4-1)*5
fact(4)=fact(3)*fact(4)*n
code before recursive call
--executes while gng down
code after recursive call
--executes while returning


'''
'''
5!=5*4*3*2*1
  =(n-1)!*(n-2)!.....n
  fact(n)fact(n-1)*n
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)
factorial(5)=factorial(4)*n
factorial(4)=factorial(3)*n
factorial(3)=factorial(2)*n




'''
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)
factorial(5)
#Task: sum of numbers

def sum(n):
    if n == 0:
        return 0
    return n + sum(n - 1)

print(sum(5))

#finonacii:

def fibonacci(num):
    if num <= 1:
        return num
    return fibonacci(num - 1) + fibonacci(num - 2)

for i in range(5):
    print(fibonacci(i), end=" ")
    
#Task:reverse of a string
def reverse_string(s):
    if len(s) == 0: 
        return s
    return reverse_string(s[1:]) + s[0]

print(reverse_string("hello"))
#unwinding--->returning phase

'''
Problem:4
given with n=1234
perform sum of all digits
1234=1+2+3+4=10

'''
n = 1234
def sum(n):
    if n == 0:
        return 0
    return (n % 10) + sum(n // 10)

print(sum(n))
#problem:5
#check palindrome of a string
def is_palindrome(s):
    if len(s)<=1:
        return True
    if s[0]==s[-1]:
        return False
    return is_palindrome(s[1:-1])
s="madam"
print(is_palindrome(s))


'''
problem:6
print the numbers from N to 1
N=5
5 4 3 2 1 

'''
def print_n(n):
    if n == 0:
        return
    print(n, end=" ")
    print_n(n - 1)

print_n(5)