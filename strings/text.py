'''
strings: one of the most important topic

strings are sequence of characters:
Enclosed in ---> '', "" , ''''''.

                       mutability 
                       /      \
                    mutable   Immutable
                       |         |
                     change   can't change

strings are immutable

Example:

name = "Aanish kumar"
name[0] = "M" ----> error ( )

#memory space 
str = "S T R I N G"
       0 1 2 3 4 5

#accessing the elements:

'''

name = "Manish"
      # 012345
print(name)

print(name[0])

print(name[0:3])
#length of the string
print(len(name))


str ="college" 


#slicing:

#str[start,end,step]

print(str[0:3])

'''
str = " C O L L E G E "
        0 1 2 3 4 5 6
       -7-6-5-4-3-2-1

str[-1:-4]
str[6:3]


str[-1]  ----> last character of the string

str[-2] -----> econd last character of the string 

str[10] ---> Index error (out of range)

#ommiting start
str[:3] ----> col

str[3:] --> lege

#step slicing:
str[0:6:2] ----> CLE
'''
name = "guna"
name[::-1]
print(name[::-1])

