#Bitwise &
#1 only  if both bits are 1 
'''
A   B     A&B
0   0      0
0   1      0 
1   1      1
1   0      0


'''

# 8 4 2 1


#5 ----> 0 1 0 1
#3 ----> 0 0 1 1
#& ----> 0 0 0 1  ----> 1

print(5&3)
print(6&2)


'''  
Real life:
permission systems, making operations
checking flags 
'''


#Bitwise  OR
# 1 if any one bit is 1

'''
A  B    A|B
0  0     0
0  1     1
1  1     1
1  0     1

'''
#Example :
'''
5 ---> 0 1 0 1
3 ---> 0 0 1 1
| ---> 0 1 1 1
'''
print(5|3)
print(12|4)



#Bitwise XOR --> IMP Interviews
#same bits  --->  0
#Different bits ---> 1

#1 if both bits are differents

'''
A   B     A^B
0   0      0
0   1      1
1   1      0
1   0      1
'''

'''
6 --->  0 1 1 0
2 --->  0 0 1 0
^ --->  0 1 0 0

'''
print(6^2)  #4


#swap the numbers without using a 3rd variable

#input = 5 ,3 
#output= 3 ,5

a = 10
b = 5

a = a+b
#a = 10+5 = 15
b = a-b
#b = 15- 5 = 10
a = a-b
#a = 15 - 10 = 5
print(a,b)

#perform the same operations using XOR(swapping)

'''
a = a^b
#a = 5^3 ---> 6
b = a^b
#b = 6^3 ---> 5
a = a^b
#a= 6^5 ---> 3
'''
a = 5
b = 3 

a = a^b
b = b^a
a = b^a

print(a,b)


#Bitwise NOT
#0 --> 1
#1 --> 0

print(~5) #-6

# ~n = -(n+1)

print(~10) #-11

#Low level memory operation

#<< left shift operator

#rule--> shift the bits to left


'''
5 -->   0 1 0 1
<< -->  1 0 1 0 ---> 10
'''
print(5<<1) #10


# formula ==> n<<k = n*2^k (for n number of shifts)

#Right shift : shift the bits to right

print(8>>1) #4

'''
8 --->  1 0 0 0 
>> -->  0 1 0 0  #4
'''
# formula  = n>>k = n/2^k(for n number of shifts)

print(16>>2) #4
print(12>>6) #0

print(13>>7)
print(17>>8)

