'''
nested loop : loop inside the loop

first loop: outer loop ---> row
second loop: inner loop---> column


'''

#Example:

i = 1

while i<=3:

    j = 1
    while j<=2:
        print(i,j)
        j = j + 1
    i = i + 1

    
'''
For loop:

for outer in range():
    for inner in range():
        #code

for every row:
    for every student in that row:
        #greet the studeents


outer loop runs once
    inner loop runs completely
outter loop runs twice
    inner loop runs completely

until unless the inner loop complete it iteration 


why nested loops are used?
1.pattern problems
2.matrix operations
3.tables 
4.games
5.grid systems
6.comparing the elements


'''
#How nested loop works using for:

for i in range(1,4):

    for j in range(1,3):

        print(i,j)

'''
#task : square - star patterns using for loop in python

*****
*****
*****
*****
*****
'''


#n = 5
#for i in range(n):
#  print("*" * n)




i = 1
for i in range(1):
    j = 1
    for j in range(1,7):
        print("*" * j)

    print()




