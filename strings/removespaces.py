'''
problem -6

remove spaces without using strip()

Example:
input : " Hell o "
output : "Hello"

'''
n = input("Enter the string:")
for ch in n:
    if ch != " " :
        print(ch, end="")