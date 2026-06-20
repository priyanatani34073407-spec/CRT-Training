'''
example 9 
    *
   * *        
  * * *     
 * * * *     
* * * * *    


Row   |   spaces   |  stars
 1          4           1
 2          3           2
 3          2           3

 spaces = n - 1
 stars = i 
''' 

n = int(input("Enter the number:"))
for i in range(1,n+1):
    #leding spaces
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*", end =" ")
    print()