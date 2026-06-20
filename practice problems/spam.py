'''
sms ---> click on this link
to get 100rs

if sms has "click on link"
    print("spam")

win money 200000 by playing game 



message = input():

if "win money" in message:
    print("spam message")

'''

#Taking the message from the user:
message = input("Enter the message:")

#convertion of message to lower
message = message.lower()

#spam --- detection

if " win money" in message:
    print("Spam message detected")
elif "free offer " in message:
    print("spam message detected")
elif " click  this" in message:
    print("spam message detected")
else:
    print("No spam")



'''
a = 10
b = 10
a is b --> True/False

is --->

a in b ? --? false

in ---> checks for the value

a = [1,2,3]
b = [1,2,3]
c = a
is --> identify (memory location)

a is b? ---false
a in b? ---false

a in b mean it checks the'a'varaiables is in the list or not
a ----> [1,2,3] false

1 in b ? True 

a is c ---> True

identity : is , is not 
memeber ship operators : in and not in 
'''