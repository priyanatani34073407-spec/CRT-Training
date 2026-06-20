'''
problem:11
swap the first and last elements in a list
a=[1,2,3,4,5]
output=[5,2,3,4,1]
logic flow:
                store the first element in a variable
                       |
                store the last element in a variable
                       |
                swap the first and last elements
                       |
                    print the list

'''
a=[1,2,3,4,5]
a[0],a[-1]=a[-1],a[0] #0r a[0],a[4]=a[4],a[0]
print(a)