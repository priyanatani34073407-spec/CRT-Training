'''
problem:10
check the wheather the given key exist in the list :
b = [10,20,30,40]
key = 30 
output : element found 
'''
a=[10,20,30,40]
key = int(input("Enter the element:"))
if key in a:
    print("element found")
else:
    print("element not found")


    #or
a=[10,20,30,40]
key = 30
found = False
for i in a:
    if i== key:
        found = True
        break
if found:
    print("element is found:")
else:
    print("element is not found:")
