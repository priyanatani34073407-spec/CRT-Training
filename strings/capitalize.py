'''
problem : 9

capitalize the first and last letter of each word in the string 

Example:
input: "hello world"
output: "HellO WorlD"

'''
n = input("Enter the string: ")
words = n.split()
for word in words:
    if len(word) == 1:
        print(word[0].upper(), end=" ")
    else:
        print(word[0].upper() + word[1:-1] + word[-1].upper(), end=" ")


        