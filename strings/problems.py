'''
check whether a character is alphabet or not 

logic flow:
read the charachter ---->

A-Z ==> 65  - 90
a-z ==> 97  - 122
ASCII  =  chr(ch),ord(ch)
'''



ch = input("Enter a character: ")
if len(ch) == 1:
    asci = ord(ch)
    if (65 <= asci <= 90) :
        print(f"'{ch}' is an alphabet.")
    else:
        print(f"'{ch}' is NOT an alphabet.")
else:
    print("Please enter exactly one character.")



    