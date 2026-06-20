#task : create a string with your friends name 
#split the  names to in a lsit 
#join the string"_"
#traverse over the string and find the index of the name starting with "A"
#count the length of the name and check the "a" occurance
#print the frnd name with 30 spaces 
name = "Guna kavya basheera prasanna anusha"
print(name.split())
list = name.split()
print(list)


for i in list:
    if i.startswith("a"):
        print(i)
    
new = i
print(len(i))
print(i.count("a"))
print(i.center(30))








