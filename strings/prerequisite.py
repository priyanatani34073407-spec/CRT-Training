'''
count the frequency of the character

Example:

input : aaabc
output : a:3 b:1 c:1
'''

n = input("Enter the string")
dict ={}

for i in n:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1

for i in dict:
    print(i, ":", dict[i])