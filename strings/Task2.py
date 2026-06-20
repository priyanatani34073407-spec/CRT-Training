#task : reverse your name  without using slicing

name = "Gunasri"
reverse = ""
for i in range(len(name)-1,-1,-1):
    reverse = reverse + name[i]
    print(reverse)
   