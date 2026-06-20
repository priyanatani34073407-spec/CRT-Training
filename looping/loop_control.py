'''
Loop control :

1.Break : It stops the exceution of the loop immediately
(Terminate the loop immediately)

2.continue: skips the correct iteration 

3.pass : do's nothing

'''

#Example : Break Statement

i = 1

while i <= 10:
    if i == 5:
        break  #Terminates at 5
    print(i)
    i += 1

#Example : 
# continue  statement : skip the current iteration and moves forword

for i in range(1,11):
    if i == 5:
        continue
    print(i)


#pass : do's nothing (Provides the place holder for code)

for i in range(1,11):
    pass

#write a progrm including break, contiune, pass

for num in range(1, 11):
    if num == 3:
        pass 
       

    if num % 2 == 0:
        print("Hello")
        continue 

    if num == 7:
        print("Welcome")
        break

    print("gunasri")


#summary
'''
Q1: diff b/w for and while

for : used when num of iterations are known
Best for iterating over the sequence

while: unknown num of iterations
best for condition controled loops
best for condition based repitions
it exceutes until the condition is true 

Q2: what makes the loop infinite?
when condition never makes false becomes an infintie loop

Q3: can we use else with while?

i = 1
while i <= 3:
    print(i)
    i += 1
else:
    print("Loop is finished")

Note: Else won't work if there is a break statement
'''