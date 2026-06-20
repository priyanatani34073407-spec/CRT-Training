'''
Error:An Error is a problem in the 
program causing abnormal termination
1.Syntax Error
2.Run time errors--- Exceptions
   ---> Run time occurs while executing the program
Example:
a=10
b=0
c=a/b  ---> these will rasie the exception like ZeroDivisionError

3.Logical Errors:
  Program run but gives wrong output
  Example:
  print(2*3+5)

What is exception Handling?
 Exception Handlng is a mechanism to handle run time 
 errors gracefully without stopping the program .

 Without Exception:
 1.Program crashes
 2.Poor user experience
 3.Data losspossible
 
 with Exception:
 1.Program will excutes normally
 2.Proper error message
 3.Safer applications


 #Basic exception:
 syntax:
 keywords: try,catch,finally,raise

 try:
    risky code
 except:
    Handling code
'''

#Lets write our first program
try:
    num =int(input("Enter a number:"))
    print(10/num)
except:
    print("Some error occured")
#Risky code will be inside try
#If exception occurs --> Except executes

#Above is not a good practice
#Hide actual problem
# It would be difficult to debug

try:
    num =int(input("Enter a number:"))
    print(10/num)
    #Handling Zero Division Error 
except ZeroDivisionError:
    print("Cannot Divide With 0")
    #Handling Value error 
except ValueError:
    print("Input should not be a string")

'''
common python exceptions:
1.ZeroDivisionError ---> when we Divide with 0
2.ValueError --> Invalid input 
3.TypeError --->When we give wrong data type
4.IndexError ---> when we pass invalid index 
5.KeyError ----> when we pass a Invalid Dictonary key 
6.FileNotFoundError ---> File Missing
7.AttributeError ---> Invalid Attribute
8.NameError ---> Variable is not defined 
'''
#Example:
try:
    lst=[10,20,30]
    index=int(input("Enter the index:"))
    print(lst[index])

except IndexError:
    print("Index out of Range")
except ValueError:
    print("Please Enter the integer")
#We can write else block without of statement in the exception block
#Else :If no exception occurs
'''
try:
    code
except:
    handling
else:
    success block
'''
#Example 
try:
    lst=[10,20,30]
    index=int(input("Enter the index:"))
    print(lst[index])

except IndexError:
    print("Index out of Range")
except ValueError:
    print("Please Enter the integer")

else:
    print("No Exception occured")

#Another example:
try:
    num=int(input("Enter the number:"))
    result=100/num
except ZeroDivisionError:
    print("Cannot Divide With 0")
else:
    print(result)

#finally
'''
finally block excutes always 
used for:
1.closing files
2.closing database connections
3.Claenup actitves

try:
    code
except:
    handling
finally:
    clenup code 
'''
try:
    file=open("data..txt")
except FileNotFoundError:
    print("File not found")
finally:
    print("Exceution completed")

#ATM Machine
try:
    print("Transaction is procesing")
except:
    print("Transaction failed")
finally:
    print("Thanks for using ATM")

try:
    a=10/0
except ZeroDivisionError as e:
    print("error",e)