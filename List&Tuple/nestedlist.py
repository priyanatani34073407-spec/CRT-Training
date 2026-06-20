#nested list:
a = [[1,2,3],[4,5,6]]
print(a[0])
print(a[0][0])
print(a[0][1])

#Iterating over the list

a =[10,20,30,40]
for i in a:
    print(i)

#range()
for i in range(len(a)):
    print(a[i])

#list comprehensions: ----> very important for interviews 
#[expression for variable in iterable]

#Example:
squares = [x*x for x in range(1,6)]
print(squares)
