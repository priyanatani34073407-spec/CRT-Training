'''
input : aaabbbcde
output : a3b3cde


'''
n = input("Enter the string : ")
result = ""
count = 0
for i in range(len(n)):
    count += 1
    if i == len(n) - 1 or n[i] != n[i + 1]:
        result += n[i]
        if count > 1:
            result += str(count)
        count = 0


print(result)
