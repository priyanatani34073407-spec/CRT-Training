'''
problem 1: sum of the elements

give a list of integers,find the sum
'''
a = [10,2,50,60,70]
total = 0
for i in a:
    total+= i
    print(total)

#time complexity:0(n)


'''
problem - 2
find the maximum elements 
b = [10,50,90,100,150] 
find max?
'''
b = [10,50,90,100,150]
max = b[0]
for i in b:
    if i>max:
        max = i
print(max)
    