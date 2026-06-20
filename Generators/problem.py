def fibonacci(limit):
    #first two numbers 
    a=0
    b=1
    #loop until the limit 
    while a<= limit :
        #generate the current value
        yield a

        #update the values
        a,b=a+b
x=fibonacci(20)

for i in x:
    print(i)