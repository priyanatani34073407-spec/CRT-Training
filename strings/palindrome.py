#Tak3
'''
"madam" ==> "madam"

'''
n = input("Enter the string:")
reverse = (n[::-1])
if(n == reverse):
    print("It Is a Palindrome")
else:
    print("It is not a palindrome")




n = input("Enter the string:")
reverse = ""
for i in range(len(n)-1,-1,-1):
    reverse = reverse + n[i]
    print(reverse)
if (n == reverse):
    print("It is a palindrome")
else:
    print("It is not a plaindrome")