'''
what is dict?
lsit---> collection of orderd elements
mutable because it can modified
tuple ---> collection of ordered elements 
immutable because it cant be mofifed due to immutability

dict: collection of key value pairs
     key : values
     80: "Guna sri"
     dict:{}

#mutable: can be modified  
# 'Keys' are immutable and 'values' are mutable
# dictionary not allows duplicates of keys 
# values can allow duplicates 
# No fixed indexing
#searching is very efficient :O(1)
#dict uses hashing techniques to search hence O(1)

why we use dict?
1.labels
2.properties
3.mapping the relationships   

list = ["guna sri",80,21]

#creation of dictionary
METHOD = 1
student={
    "Name":"Guna sri",
    "RollNO": 80,
    "Age" : 20
}

'''
#creation of dictionary

#METHOD = 1
student={
    "Name":"Guna sri",
    "RollNO": 80,
    "Age" : 21
}
print(student)

#METHOD = 2
student1 = dict(name = "Guna sri" , age = 21 , Branch = "CSE-AI")
print(student1)

#METHOD = 3: Empty dictionary
data ={}

print(data)


#list =[10,20,30,40]
#        0  1  2  3
# list[0]

print(student["Name"])
print(student["Age"])

'''

features           list                dict 
ordered            yes                  no
access(indexing)   yes                 keys no
arr[0]             yes                student["keys"]



'''
employee = {}
employee["Name"]= "Guna sri"
employee["Age"]= 21
print(employee)

#update the value
employee["Age"]= 24
print(employee)

#delete the value
employee.pop("Age")
print(employee)

#2nd method delete 
del student["RollNO"]
print(student)

#dictionary method

#keys() --> returns the keys 
print(student.keys())

#values() ---> returns all the values 
print(student.values())

#Items() ---> returns all the values in the dictionary 
print(student.items())


#when i use this---> key error 
#access the elemets
print(student.get("Branch"))
#none

#update()---> add multiple elements 
student.update({"Branch":"CSE-AI","college":"CITY"})
print(student)

#popitem: removes the last inserted pair 
student.popitem()
print(student)

#looping on dictionary
for i in student:
    print(i)

#iterating on values:
for value in student.values():
    print(value)

for key,value in student.items():
    print(key,value)

#nested dictionaries : dict inside dictionary
students = {
    "s1":{
        "Name":"Rajesh",
        "Branch":"AI"

    },
    "s2":{
        "Name":"vijay",
        "Branch":"AI"
    }
}
print(students["s1"]["Name"])


#can i store list  inside the dict?
student = {
    "Name":"Gunasri",
    "Marks":[90,80,98,96]
}
print(student)

#you can store multiple dict in lit 

students=[
    {"Name":"Gunasri","Branch":"AI"},
    {"Name":"vijaya","Branch":"AI"},
]
students[0]["Name"]

#dict comprehension

#{key:values for variables in iterable}
squares = {x:x*x for x in range(1,11)}
print(squares)

#keys: rules
'''
int
string
list --- no
dictionary

student = {
    1:"Manish",
    "Roll":08,
    (1,2):"tuple"
    [1,2,3]:"List" # List is not be used as a key 
    {"Name":"Manish"}:"Hello" #cant use 
}


'''

'''
copy()
#shallow copy()



'''
student = {
    "Name":"Manish",
    "RollNo":8
}
b = student.copy()
print(b)

student["RollNO"]=9
print(student)

print(b)

c=student
print(c)

student["RollNO"]=10
print(student)

''''
#why dict is faster ?
#Hashing --- dict stores data in Hashtable
#time complexity "O(1)
searching ---> O(1)
insert,deleting --->O(1)
'''
data ={
    "a":1,
    "a":2
}
print(data)

