'''
Task 4:

count the vowels in a string:

'''
n = input("Enter the string:")

count = 0
for i in n:
    if i in "aeiou":
        count = count+1
    
print(count)
