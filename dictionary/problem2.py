'''
create a  dictionary with employee details 
now add branch and phone number at a time 
fetch all the key and values using loop 
make sure the copy before deleting any pair 
pop the last added pair
print the pairs without deleting
addon: make the employee nested dictionary with multiple employees 
now print key values using looping

'''
employee = {
    "Name":"Gunasri",
    "Age":21,
    "Roll":80
}
employee.update({"Branch":"CSE-AI","Phone":9951123733})
print(employee) 
for key,value in employee.items():
    print(key,value)
employee_copy = employee.copy()
employee.popitem()
print(employee)
print(employee_copy)
students = {
    "s1":{
        "Name":"Gunasri",
        "Age":21,
        "Roll":80
    },
    "s2":{
        "Name":"vijaya",
        "Age":21,
        "Roll":77
    }
}
for key,value in students.items():
    print(key,value)
