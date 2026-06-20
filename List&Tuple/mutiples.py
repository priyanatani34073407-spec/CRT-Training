'''
problem:24
count the multiples of 3
input=[3,5,9,12,14]
output=3
'''
n = int(input())
a = list(map(int,input("enter the numbers:").split()))
count = 0

for i in a:
    if i%3 == 0:
        count += 1
print(count)
