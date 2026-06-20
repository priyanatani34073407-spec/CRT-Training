'''
what is list?
list: collection of ordered elements
                         mutability 
                       /      \
                    mutable   Immutable
                       |         |
                    can modify   can't modify


list is mutable :

Allow's duplicates ----> yes list allows duplicates
#dynamic in size.

#syntax:

list_name = [elements]
stores hetrogenous elements

'''
numbers = [10,20,30,40]
print(type(numbers))

data = [10,10.4,"python",True]
print(data)

#accessing the elements

a = [10,20,30,40]
    # 0  1  2  3

print(a[0])
print(a[2])

#check the mutability
a[0]=60
print(a)

#negative indexing
a = [10,20,30,40]
   # -4 -3 -2 -1
print(a[-1])
print(a[-2])

#slicing
#list[start,end,step]
print(a[0:3])
print(a[:3])
print(a[::2])

#list methods
#append
b = [10,20]
b.append(30)
print(b)

#extend: add multiple elemets
b.extend([40,50,60,70])
print(b)

#append ---> insert
#append adds the element at the ending but insert adds the element in the specific index
b.insert(5,55)
print(b)

#remove ---> removes the elements 
b.remove(55)
print(b)

#pop ---> removes the element based upon the index value 
b.pop(-1) 
print(b)

#clear ----> deletes all the elements 
b.clear()
print(b)

#index---> returns the position of the element
c = [10,20,30,40]
print(c.index(20))


#count(): counts the occurance of the element
print(c.count(30))

#reverse():
c.reverse()
print(c)

#copy(): creates the copy
d = c.copy
print(d)

#sorting the list :
a = [5,0,2,4,3,1]
#sort method ---> sorts in ascending order
a.sort()
print(a)
#sorting in descending order :
a.sort(reverse=True)
print(a)

#sort vs sorted : creates a new list 
b=sorted(a)

print(b)

#