'''
#string traversal:

name = "C h a l a p a t h i"
        0 1 2 3 4 5 6 7 8 9

for i in name :
    print(i)


for i in range(len(name)):
    print(i)


#Title

'''


name = "Chalapathi"
for i in name:
    print(i)


for i in range(len(name)):
    print(name[i])


for ch in range(len(name)):
    print(ch,name[ch])


print(name.upper())
print(name.lower())


#title ---> 
str = "python programming"
print(str.title())

#capitalize
#only
print(str.capitalize())

# College_name = " Chalapathi "
College_name = " Chalapathi"
#strip -- Removes the extra spaces 
print(College_name.strip())

#Replace
text = "I Love programming"
print(text)
print(text.replace("Love","Hate"))
replaced_text = text.replace("Love","Hate")
print(replaced_text)


Fruit = "banana"
#Find the frequency of "a" 
print(Fruit.count("a"))

#startswith ---->

print(name.startswith("C"))

#endswith --->
text = "python"
print(text.endswith("py"))

#split()

str = "Python C Java"
print(str.split())


#join
separated = str.split()
print(type(separated))


#use join --> list ---> string
#python-c-java
new = ("-".join(separated))
print(new)
#searching inside the strings

#  find()---->
print(new.find("python"))

print("python" in new)

#INDEX()

text = "Python"

#print(text.index("z"))

#which is safe find() or index()
# find() is afe to use

#string formatting 

name = "vijaya"
age = 20
#F- string method
print(f"My name is {name} and age is {age}")#Reusability
#old college method
print("name:",name,"and age is :",age,)

#Format method ()

print("Welcome{}".format(name))

#Escapinf characters or sequence

print("hello \n world")
print("Hello \t world")

#R- strings (regax-regular experssions)
path = r"c:// downloads/photos/pic.jpeg"

'''
r ---> tells to your interpreter that there are no escaping
characters in path
'''

#swapcase()----?
text = "PyThon"
print(text.swapcase())

#case fold ---stronger lower conversion
print(text.casefold())

#center method ---> 
print(text.center(10))


