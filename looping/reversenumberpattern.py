'''
example 6
5 4 3 2 1
5 4 3 2
5 4 3
5 4
5

observations :
1.number always starts with n 
2.in every row last number is decreases in every row
'''

n = int(input("Enter the n value :"))

for i in range(n):
    
    for j in range(n,i,-1):
        print( j,"", end = "")

    print()
'''
start ---> start index
stop ----> stop index
step ---> increment /decrement



'''