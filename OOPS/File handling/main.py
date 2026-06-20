'''



























#opening the files
Syntax:

file = open("Filename","mode")

'''
# r will tell to python that line doesn't have any escaping characters
file=open(r"C:\Users\DELL\OneDrive\Desktop\Python_ training\OOPS\File handling\data.txt","r")
print(file)
'''
---------------------------------------------------------------
     Mode                   |                Meaning
---------------------------------------------------------------
      r                     |                 Read
      w                     |                 Write
      a                     |                 append
      x                     |                 create
      r+                    |                 read+write
      w+                    |                 write+read
      a+                    |                 append+read
      rb                    |                 read binary
      wb                    |                write binary
----------------------------------------------------------------------------------
'''
try:
    file=open(r"C:\Users\DELL\OneDrive\Desktop\Python_ training\OOPS\File handling\data.txt","r")
    data = file.read()
    print(data)
    file.close()
except FileNotFoundError as e :
    print("No File Found",e)

#Write mode
file=open(r"C:\Users\DELL\OneDrive\Desktop\Python_ training\OOPS\File handling\data.txt","w")
file.write("Hello Student ")
file.close()

#Creates file if not exists
#deletes the old one and add new content 

#append -mode
file=open(r"C:\Users\DELL\OneDrive\Desktop\Python_ training\OOPS\File handling\data.txt","a")
file.write("\nHow are you?")
file.close()

#create mode -x
#file=open("newfile.txt","x")
#Gives FileExistsError if already available
#read()
file = open("newfile.txt","r")
print(file.read())
file.close()
#Readline
file=open("newfile.txt","r")
print(file.readline())
file.close
#3.readlines()-reads multiple lines
lines = file.readlines()
print(lines)
file.close()

#Readlines ---> converts to list

#Writes the data to file
file = open("newfile.txt","w")
file.write("Manish\n")
file.write("rahul\n")
file.close()

#writelines():writes list data 
names=[
    "rahul\n"
    "anjali\n"
    "rajesh\n"
]
file=open("newfiles.txt","w")
file.writelines(names)
file.close()

#pointers method
#returns the current cursor position
#tell()
file=open("newfiles.txt","r")
print(file.tell())
file.read(5)
print(file.tell())
file.close()

#seek(): Moves the cursor position 
file=open("newfiles.txt","r")
file.seek(3)
print(file.read())
file.close()

#with open()
with open("newfiles.txt","r") as file:
    print(file.read())
#automatic closing 
#student record system
name = input("Enter student name:")
marks=input("Enter the marks")
with open("newfile.txt","a") as file:
    file.write(name + ""+ marks + "\n")
print("Record Saved")

