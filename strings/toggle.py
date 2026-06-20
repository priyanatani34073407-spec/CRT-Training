'''
Toggle each character

 logic flow:   
            1. transverse each character


'''
s = input("Enter the string:")
n = ""
for ch in s:
        if ch .isupper():
                n += ch.lower()

        else:
                n += ch.upper()
        print(n)
                
