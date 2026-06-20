'''
find all the odd numbers in a list
note:take the lsit as input from the user



'''
n = int(input())
a = list(map(int,input("Enter the numbers:").split()))
for i in a:
    if i%2!=0:
        print(i,end=" ")
    
