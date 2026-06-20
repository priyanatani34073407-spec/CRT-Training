'''
problem-8
Find the largest odd number:

Example: 
input: [1,2,4,5,6,9]
output = 9
'''
a = [1,2,4,5,6,9]
largest_odd = -1

for i in a:
    if i %2!=0:
        if i >largest_odd:
            largest_odd = i
print(largest_odd)