'''
Remove the vowels from the string

example: Input: Hello
Output : Hll
'''
n = input("Enter the string:")
for ch in n:
    if ch not in "aeiouAEIOU":
        print(ch, end="")
        