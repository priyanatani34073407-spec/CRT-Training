'''
Iterators:
Gives one element at a time on demand 

python referses iterations:
memory efficiency 
controlled access

Iterable: is an object can be looped
1.list 
2.tuple
3.sets
4.dict
.strings


Examples:
nums =[10,20,30,40]

for x in nums:
    print(x)

#syntax:
iterable_object = [1,2,3,4]
it = iter(iterable_object)
print(it)

iterable ---> iterator

'''
iterable_object = [1,2,3,4]
it = iter(iterable_object)
print(it)
print(next(it)) # element printed and pauses it 
print(next(it)) # here resumes and print one more elemen and pauses there 
print(next(it))
print(next(it))
#print(next(it))# when the condition i meet the iteration will be stop
'''
list
 |
iter()
 |
iterator

x=[1,2,3,4]
       p
for x in nmus:
    print(x)

it=iter(nums)
while True:
    try:
        x = next(it)
        print(x)
    expect StopIteration:
        break


How loop in python works internally?
Iterators --- will be used internally
'''
nums =[10,20,30,40]
it=iter(nums)
while True:
    try:
        x = next(it)
        print(x)
    except StopIteration:
        break

'''
nums =[2,3,4]
it = iter(nums)
print(next(it)) #2
print(next(it)) #3
print(next(it)) #4
print(next(it)) #StopIteration
'''
name ="python"

it=iter(name)
print(next(it))


t =(1,2,3)
it = iter(t)
print(t)


d={"a":10,"b":20}
it = iter(d)
print(next(it))


nums=[i for i in range(100000)]

#huge memory 

#iterator approch 
nums = iter(range(100000))

#only the current element
#will be processed

#creating a custom iterator
#count

class Count:
    #constractor
    def __init__(self,limit):#self keyword referce to current element 
        self.num = 1
        self.limit=limit

    def __iter__(self):
        return self
    def __next__(self):
        if self.num > self.limit:
            raise StopIteration
        x = self.num
        self.num +=1
        return x
    
#object creation
c = Count(5)
for i in c:
    print(i)




class Even:
    def __init__(self,limit):
        self.num=2
        self.limit = limit
    #This method makes the object iterable
    #it returns the iterator object itself
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num > self.limit:
            raise StopIteration
        x= self.num
        self.num +=2
        return x
    
e = Even(10)

for i in e:
    print(i)

