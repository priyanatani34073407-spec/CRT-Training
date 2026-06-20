'''
CSV ----> Comma separted values
used:Excel,reports,databases
Example:
name,age,branch
manish,21,ds
rahul,cse,21

'''
import csv 
with open("Students.csv","w",newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Age","Branch"])
    writer.writerow(["Rahul",23,"CSE"])
    writer.writerow(["Sravani",24,"CSE"])
#Read CSV
with open("Students.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

#binary file handling
file = open("cat.jpeg","rb")  
data = file.read()
print(data)
file.close()
