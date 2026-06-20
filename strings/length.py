'''
Find the length of the strings 
withour using len() function

work flow:
         1. Initialize a count = 0
                    |
         2.traverse the string
                    |
         3.Increment the counter for each other
                    |
         4.print(counter)

'''
s = input("Enter the string:")

count = 0
for ch in s:
        count = count+1

print("length:",count)