'''
problem:27
Move all the negative numbers to the left 
give a list of integers,move all the negative 
to the beginning of the list 
note: maintain the order

Example:
input:[1,-2,3,-4,5]
output:[-2,-4,1,3,5]


'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
negatives = []
for i in a:
    if i < 0:
        negatives.append(i)
positives = []
for i in a:
    if i >= 0:
        positives.append(i)
result = negatives + positives
print(result)

