'''
find the frequency of the element
example:
input:[1,2,2,3,3,3]
outut:[1,2,3]


'''
n = int(input("Enter the number of elements:"))
a = list(map(int,input("Enter the numbers:").split()))

dict={}
for i in a:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
for i in dict :
    print(dict[i],end=" ")
