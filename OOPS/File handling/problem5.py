'''
a company stores logs in a file:
write a python program:
count:
total lines
Error messages
Warning messages
Info messages
display analysis report
'''

'''
A company stores server logs in a file
write apython program
1.Read log.txt
then count
total lines
error msg
warning msg
info msg
display analasis report

'''
class Server:
    def company(self):
        try:
            # Writing into file
            with open("login.txt", "w") as file:
                file.write("some error in the code\n")
                file.write("systems gives warning msg\n")
                file.write("enter some info about you\n")

            # Reading the file
            with open("login.txt", "r") as file:
                lines = file.readlines()

            error = 0
            warning = 0
            info = 0

            for line in lines:
                if "error" in line:
                    error += 1
                elif "warning" in line:
                    warning += 1
                elif "info" in line:
                    info += 1

            print("Log Report")
            print("Total lines:", len(lines))
            print("Errors:", error)
            print("Warnings:", warning)
            print("Info:", info)

        except FileNotFoundError as e:
            print(e)

obj = Server()
obj.company()