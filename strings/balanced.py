n = input("enter the string: ")
vowels = "aeiou"

vowel_count = 0
consonant_count = 0


for char in n:
    
    if char.isalpha():  
        if char.lower() in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

print("Vowels:", vowel_count)
print("Consonants:", consonant_count)

if vowel_count == consonant_count:
    print("balanced")
else:
    print("imbalanced")