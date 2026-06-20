'''
problem : 7
remove brackets from the algebric expersssion

Example:
input : " (a+b)* {c-d}"
output : "a+b*c-d"
'''

n = input("Enter the strings: ")
for ch in n:
    if ch not in "(){}[]":
        print(ch, end="")