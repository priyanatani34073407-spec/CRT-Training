'''
problem - 5
Remove all the characters from the string except the alphabets

Example: 
Input : "Hel@123lo"
output : "Hello"
Logic flow:
           1.Traverse over the string 
                     |
           2.keep only the alphabets 


'''
n = input("Enter the string:")
for ch in n:
    if ch.isalpha():
        print(ch, end="")