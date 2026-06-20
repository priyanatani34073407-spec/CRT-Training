'''
Task:5
count character in a file
'''
with open("Students.csv", "r") as file:
    data = file.read()
    print("Total characters:", len(data))