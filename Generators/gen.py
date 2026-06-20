'''
youtube: doesn't loads the whole video 
loads by :
small chuncks 
when need 

simply we can say generators work in the same format


problem with list :
list =[1,2,3,4,5]

entire list is stored in memory 

nums =[i for i in range(100000)]

python consumes:
high memory
slower


genertaor:
produces values one at a time 
only when it is needed
saves memory 

Yelid keyword:
Yelid pauses the function and 
remember the state 

return:ends the functions
yelid:pauses the function 

'''
#example
def numbers():
    yield 1
    yield 2
    yield 3
x=numbers()
print(x)

#access the numbers
print(next(x))
print(next(x))
'''
number() #call
  |
generator created
  |

1.first next()
yield 1 -->1
function paused 

2.second next()
resume from the previous position
yelid 2 ---> 2
function paused 

3.third next()
resume from previous position 
yelid 3---> 3
paused again 

generators :
 remembers the variabales
 rememeber line position
 continue from the same place 



#diff between return and yelid 
   return                         yelid 
1.Ends the function            pauses the function
2.returns single value         will return the multiple values
  by one
3.No state memory             remembers the state of the function

'''
def test():
    return 1
    return 2

print(test())



def numbers():
    yield 1
    yield 2


for i in numbers():
    print(i)
#for loop uses iter(),next() internally 

#create a generator for even numbers
def Even(limit):
    num = 2
    while num <= limit:
        yield num 
        num +=2

x = Even(10)
for i in x:
    print(i)
            
'''
num = 2 ---> yield 2 --> 2
pause

resume
num = 4 ---> yield 4 --> 4
pause

resume
num = 6 ----> yield 6 -->6
pauses 

#Memory Efficiency 

nums = [i for i in range(100000)]

Generator
nums = (i for i in range(100000))
it generates only current value

#Lazy evalution 

values are generated when needed 
generators are lazy 



#write a program for fibonacci using generators 
'''
def fibonacci(limit):
    #first two numbers 
    a=0
    b=1
    #loop until the limit 
    while a<= limit :
        #generate the current value
        yield a

        #update the values
        a,b=a+b
x=fibonacci(20)

for i in x:
    print(i)
