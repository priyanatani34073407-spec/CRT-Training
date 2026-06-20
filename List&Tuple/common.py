'''
problem:11
find the common elements in the both lists

a=[1,2,3,4,5]
b=[3,4,5,6,7]
common elements =[3,4,5]

'''
a=[1,2,3,4,5]
b=[3,4,5,6,7]
common=[]
for i in a:
    if i in b:
        common.append(i)
print(common)