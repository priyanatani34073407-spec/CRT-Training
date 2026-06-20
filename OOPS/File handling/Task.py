'''
Task1: count words in a file
with open("data.txt","r") as file:
    content = file.read()
    words=len(content.split())
    print(words)
'''
def count_words(filename):
    try:
        with open(filename, "r") as file:
            data = file.read()
            words = data.split()
            print("Total words:", len(words))
    except FileNotFoundError:
        print("File does not exist.")
    except Exception as e:
        print("Error:", e)
filename = input("Enter file name: ")
count_words(filename)

'''
Task 2:
count the lines in a file
lines = len(file.readlines())
print(lines)
'''
file = open("data.txt", "r")

lines = len(file.readlines())
print(lines)

file.close()

'''
Task3:search a word in a file
'''
with open("data.txt", "r") as file:
    data = file.read()
word = input("Enter the word to search: ")
if word in data:
    print("Word found")
else:
    print("Word not found")

'''
Task:4
copy one file to another
'''
with open("data.txt", "r") as data:
    source = data.read()
with open("destination.txt", "w") as destination:
    destination.write(source)
print("File copied successfully")

'''
Task:5
count character in a file
'''
with open("data.txt", "r") as file:
    data = file.read()
    print("Total characters:", len(data))

