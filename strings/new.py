'''
It contains at least :
1.upper case letter
2.lower cae letter
3.1 digit
4.one special character
5.length should be more than 8 characters
'''
n = input("Enter the password : ")
for i in n:
    if (len(n) >= 8 and any(i.isupper() for i in n) and any(i.islower() for i in n) and any(i.isdigit() for i in n) and any(i in "!@#$%^&*()-+" for i in n)):
        print("Strong password")
        break
    else:
        print("Weak password")