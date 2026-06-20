'''
problem:23
print the elements greater than previous elements:
input: 2 5 3 8 6
5>2 ---> yes
3>5 ---> no
8>3 ---> yes
6>8 ---> no

output: 5 8


'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
for i in a:
    if i > a[a.index(i)-1]: 
        print(i, end=" ")

        #or
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
for i in range(1, n):
    if a[i] > a[i-1]:
        print(a[i], end=" ")