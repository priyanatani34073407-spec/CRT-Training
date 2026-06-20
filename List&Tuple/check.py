'''
problemt7:
check if list is sorted or not



a =[10,20,30,60,23,80,42,51]
a.sort
'''
numbers =[10,20,30,60,23,80,42,51]


if numbers == sorted(numbers):
    print("sorted")
else:
    print("not sorted")

    #or

a =[10,20,30,60,23,80,42,51]
largest=float('-inf')
second_largest=float('-inf')
for num in a:
    if num>largest:
        second_largest=largest#-inf
        largest=num
    elif num>second_largest and num!=largest:
        second_largest=num
print(largest)
print(second_largest)