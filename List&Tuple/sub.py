'''
problem-21
replace the negative numbers with zeros
example:
input:[1,-2,8,5,-7]
output:[1,0,8,5,0]
'''
a=[1,-2,8,5,-7]
for i in range(len(a)):
    if a[i] < 0:
        a[i] = 0    
print(a)