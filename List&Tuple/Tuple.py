'''
Tuple: collection of ordered elements
#immutable :
#tuple: more faster than list
#allows duplicates

features    list     tuple
mutable     yes      no
duplicates  yes      yes
ordered     yes      yes
performance slow     fast
syntax      []       ()
tuple used for fixed data
#indexing 
t = (1,2,3,4)
     0,1,2,3
t[0]

'''
t=(1,2,3,4,5.6)
print(t)


t = (1,2,3,4)
 #   0,1,2,3
print(t[0])

#check mutabiliy
#t[0]= 9 (it is immutable)

#tuple pack and unpack

#packing 
t = (10,20,30)

#unpacking
a,b,c =(10,20,30)
  # or
a,b,c = t
print(a)
print(b)
print(c)

#tuple methods
#count:
t.count(10)
t.index(20)
print(t)

'''
why to use tuple? ---> fixed data we use tuple or else we ue list 
list:dynamic data

can tuple consist of a list?
yes 


what is the difference between append and extend?
append: individual elements
extend : multiple elements 

#differnce between list and tuple 

#sort vs sorted 



'''
t = ([1,2,3],10,3.14)
t[0].append(20)
print(t)

a = [1,2,3]
a.append([4,5,6])


t =[ (1,2,3,10,3.14)]
a.append([])
print(a)
