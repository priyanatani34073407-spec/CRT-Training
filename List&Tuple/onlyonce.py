'''
problem:26
print the unique elements:
elements which appear only once 
input[1,2,2,3,4,4]
output:[1,3]

'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
unique = 0
for n in a:
    if a.count(n) == 1:
        print(n)


