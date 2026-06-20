'''
find the maximum frequency  of the character in the string
Example:
input : aaabcd

a:3  ________>a
b:1
c:1
d:1

'''
n = input("enter the string:  ")
dict = {}
for i in n:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1
max_dict = 0
max_char =""
for i in dict:
    print(i,":",dict[i])

for i in dict:
    if dict[i] > max_dict:
        max_dict = dict[i]
        max_char = i
print("maximum frequency is:",max_dict)