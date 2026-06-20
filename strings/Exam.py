s = input()
vowels = "AEIOUaeiou"
vowels_count = 0
consonents_count = 0
for ch in s:
    if ch.isdigit():
        continue
    if ch in vowels:
        vowels_count += 1
    elif ch.isalpha():
        consonents_count += 1
if vowels_count == consonents_count:
    print("Balaned")
else:
    print("Not Balanced")