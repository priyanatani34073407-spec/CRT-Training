'''
check Anagram or not

input : SILENT ---> LISTEN
Output : Anagram

'''
n1 = input("Enter the first string:")
n2 = input("Enter the second string:")
if sorted(n1) == sorted(n2):
    print("Anagram")
else:
    print("Not Anagram")