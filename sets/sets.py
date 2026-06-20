'''
what is set ?
collection of a unordered unique elements
->unordered
->unique(Never allows duplicates)
why?
->fast searching ---> O(1)
->duplicates removal

how to create a set?
numbers ={1,2,3,4,5,6}
print(numbers)



'''
#creation of set
numbers ={1,2,3,4,5,6}
print(numbers)

numbers = {1,2,2,3,5,4,6,5,3}
print(numbers)

num = [1,2,3,3,4,4,5]
unique = set(num)
print(unique)

#checking the mutability
#numbers[0]=10
#print(numbers)

#set is unordered ---> fixed indexing(No)

numbers.add(10)

#1st way ---> create 
num = {1,2,3,4,5}

#2nd way ---> create
s = set([1,2,3,4,5])

#empty 
#empty dictionary ---> freq={}
#empty set ------> s = set()
s = set()
s.add(1)
print(s)

#multiple elements update 
s.update([2,3,4,5])
print(s)

#removing the elements
s.remove(2)
print(s)

#Discard:
print(s.discard(10))#---> it is safe deleting for not getting any error 

#pop():Delete the random elements
s.pop()

#clear():


# is and in are used for boolen values
print(20 in s)

print(20 is s)


'''
what is hashing?
Hashing will convert data into unique hash values


python uses:
1.Hash tables
2.Hash functions
target = 10
set ={1,2,3,4,10}


unlike linear search 
hash(10)
it directly jumps to location 

search,insert,delete ----> time complexity = O(1)


set operation:
1.Union --> denoted by  |
2.Intersection --> denoted by &
3.Difference --> denoted by 


'''

a = {1,2,3,4}
b = {5,6,7,8}

print(a|b)
a.union(b)

#intersection:

print(a&b)
print(a.intersection(b))

#Difference 

print(a-b)
print(a.difference(b))

#symmetric difference(prints uncommened elements or unrepeated elemets )
print(a^b)
print(a.symmetric_difference(b))


#subset and superset

a ={1,2}
b = {1,2,3,4}
print(a.issubset(b))

print(b.issuperset(a))

#Frozenset: Immutable vrsion of set 
#cannot add anything 
#can not delete
#cannot update
fs = frozenset([1,2,3,4,5])
print(fs)


'''
features list tuple dictionary set 
features      list          tuple         dictionary         set
ordered       YES            YES            YES              NO
mutability    YES            NO             BOTH             YES
duplicates    YES           YES             keys:NO          NO
                                            Values:YES
Indexing      YES           YES              NO              NO



can i store lit inside the set ?
1.list 
2.dict
3.set


Task: 
create a list with squares of numbers
convert the list with the squares of a number to set 
try to repeat the squares two times 
add the multiples of 2 to the same set at a single time
---> separate the set with two different sets 
1.multiples of 2
2.squares
now perform all the set operations on both
input = [100,4,200,1,3,2]
output=[4] 1,2,3,4
'''
numbers =[100,4,200,1,3,2]
squares = set()
for i in numbers:
    squares.update(i)
print(squares)
squares.update([1,4,9,16,25])
print(squares)
multiples_of_2 = set()
for i in range(1,11):
    multiples_of_2.add(i*2) 
print(multiples_of_2)
print(squares|multiples_of_2)
print(squares&multiples_of_2)
print(squares-multiples_of_2)
print(squares^multiples_of_2)
separate_squares = squares
separate_multiples_of_2 = multiples_of_2



