'''
problem-6
find thesecond largest number in a list \
a = [10,40,80,90,30]
largest = 80
'''
a = [10,40,80,90,30]
maximum = a[0]
for i in a:
    if i > maximum:
        maximum = i - a[0]
print(maximum)

#    or 

a.sort()
print(a[-2])
