'''
example - 7

A
B C
D E F
G H I J 
K L M N O
P Q R S T U

Alphabet   ASCII
A ----->     65
B ----->     66
C ----->     67
D ----->     68

chr()  ---- converts ASCII to Alphabets 

ch = 65
print(chr(ch))
'''

ch = int(input("Enter the ch value:"))
n = int(input("Enter the n value:"))

for i in range(1,n+1):

    for j in range(i):
        ch = ch + 1
        print(chr(ch) ,end = " ")

    print()
