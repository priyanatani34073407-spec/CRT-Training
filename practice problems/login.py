#Take the username
username = input("Enter the username:")


if username == "admin":
    password = input("Enter the password:")

    #nested condition
    if password == "1234":
        print("Login succesful")
    else:
        print("Wrong password")

else:
    print("Invalid username")