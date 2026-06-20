'''
1
1 3
1 3 5
1 3 5 7
1 3 5 7 9

observation : only odd numbers 

'''
n = int(input("Enter the number:"))
for i in range(1,n+1): 
    for j in range(1, i+1, 2):

        print(j  , end = " ")
    print()



#method 2 

n = int(input("Enter the number:"))
for i in range(1,n+1): 
    for j in range(1, i+1):
        odd = 2 * j - 1
        print(odd  , end = " ")
    print()