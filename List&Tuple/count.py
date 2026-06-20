'''
problem-20
count the number ending with 5

'''
a=[25,33,44,65]
count = 0
for i in a:
    if i % 10 == 5:
        count += 1  
print("The count of numbers ending with 5 is:", count)
