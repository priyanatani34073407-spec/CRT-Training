'''
lambda function:is asmall and anonymous function
function without name
defined using the key word "lambda"
can pass any number of arguments
can have only one expression
returns the value automatically (no return keyword)

normal function:

def add(a,b)
    return a+b
add(10,20)


write using lambda

add = lambda a,b:a+b

#calling the function 
add(10,20)
'''
'''
Task: write a normal function to square of num
convert the normal fun to lambda
'''
print((lambda x:x*x)(5))

#max number in 2
#c- programming 
#ternary :?:
#python : a if a>b else b
max_num = lambda a,b:a if a>b else b

'''
arr = list(map(int,input().split()))

#map():applies the function to each element of iterable

map(function,iterable)

Example:
def square():
    return x*x

nums=[1,2,3,4]
result = list(map(square,nums))
print(result)


'''
def square(x):
    return x*x

nums=[1,2,3,4]
result = list(map(square,nums))
print(result)

#write with lambda
nums=[1,2,3,4]
result = list(map(lambda x:x*x ,nums))
print(result)


#Task : Given list of numbers 
#convert each number into cube using map and lambda
nums=[1,2,3,4]
result = list(map(lambda x:x*x*x ,nums))
print(result)


'''
what is filter?
selects the elements based upon the condition 

syntax:
filter(function,iterable)

Example:
def is_even():
    return x%2==0

list=[1,2,3,4,5]
result = filter(is_even,list)
print(result)
'''


'''
#Task: Given with a list with frnds names 
#filter the name letter starting with A 
#use filter with lambda 

'''


names = ["Kavya","Mehhar","Vijjulu","Anusha"]
result = list(filter(lambda x:x.startswith("A"),names))
print(result)


'''
what is reduce()?
repeatedly applies function
Reduces the iterable to single value 
syntax:
reduce(function,iterable)

functools  ----> module
'''
from functools import reduce

nums = [1,2,3,4,5]
result=reduce(lambda a,b:a+b,nums)
print(result)


from functools import reduce
def add(a,b):
    return a+b

nums=[1,2,3,4]
result = reduce(list(map(add,nums)))
print(result)
