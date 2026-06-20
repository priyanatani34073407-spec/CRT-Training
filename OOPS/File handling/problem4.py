'''
Login Authentication System
A company wants to store user credentials
Write a program
1.Take the input from the user
2.login using uername and password
3.validate the credentials class WordAnalyzer:
4.Handle invalid login attempts 
'''
class LoginSystem:
    def register(self):
        username=input("Enter the username:")
        password=input("Enter the password:")
        try:
            with open("users.txt","a") as file:
                file.write(username + "" + password+"\n")
                print("Registration Successfull")
        except FileNotFoundError as e:
            print(e)
    
    def login(self):
        username=input("Enter the name:")
        password=input("Enter the password:")
        found = False
        try:
            with open("users.txt","r") as file:
                for line in file:
                    u,p = line.strip().split()
                    if (username==u and 
                        password==p):
                        found = True
                        break
            if found:
                print("Login Successful")
            else:
                print("Invalid Credentials")
        except FileNotFoundError as e:
            print(e)
obj=LoginSystem()
obj.register()
obj.login()



