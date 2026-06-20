'''
problem : 8
sum of digits in astring:
Input : hell23o
output : 6

identify the digits in the string and add them
'''
n = input("Enter the string: ")
sum = 0
for ch in n:
    if ch.isdigit():
        sum += int(ch)
print("Sum of digits:", sum)
