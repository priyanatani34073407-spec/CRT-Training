'''
example 5
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5


Row 1 = prints one 1's
Row 2 = prints two 2's
Row 3 = prints three 3's


outer loop = rows
inner loop = column
'''
n = int(input("Enter the n value:"))
for i in range (1,n+1):
    
    for j in range(1,i+1):

        print(i,"", end = "")
    print()
