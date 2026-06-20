'''
What is a loop ?
A loop is the block of repeat the block of code 
Instead of writing the logic again and again 
we will repeat the code.

print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")

'''
#Looping  ---- 2 types 
#1.For loop 
#2.while loop
#difference between for loop and while loop
'''
For loop ---> used when number of iterations are known
while ---> number of iterations are unknown
excutes until the condition is true

Benifits:
1.Reduces the code duplication & complexitites
2.saves time
3.make our program more effective
4.helps to automation
  
            execution flow of loops 
                      
                  start
                    |
                condition check
                    |
                True ---> Executes the block
                    |
                repeat 
                   |
                false ---> stop

'''
#For loop : it iterates on the sequence
#list, tuple, range, strings

'''
c - progra


python:

list ---> collection of ordered elements
list ---> [,,,,,]
list is mutable

'''

frnds = [ "Rajesh", "Suresh", "Ramesh"]

#syntax:

#for var in sequence:
#    statements

for frnd in frnds:
    print(frnd)

#2nd way
#range(start, end-1,step)
#range(1,11)

for i in range(5):
    print(i)


for i in range(1,16):
    print(i)


#Task1: mutiplication table of 5 
for i in range(10):
    print(5*i)

#Task2: sum of numbers(1,6)
total_sum = 0
start = 1
end = 6

for i in range(start, end + 1):
    total_sum += i
    if i == end:
        print(i, end=" ")  # Last number, no plus sign
    else:
        print(i, end=" + ")  # Add plus sign for intermediate numbers

print(f"= {total_sum}")

#method 2  for sum of the numbers

total = 0
for s in range (1,21,):
    total +=s
print(total)

#or 
#method 2  for multiplication
num = 8

for i in range(1,21):
    print(num,"x",i,"=",num*i)

#Task 3: s = "Guna Sri Durgapriya" now count char in your name using for loop

s ="Guna Sri Durgapriya"
count = 0
for char in s:
    count += 1
    print(count) 

#method 2  for count
word = "Elephant"
char_count={}

for i in word:
    if i in char_count:
        char_count[i] += 1
    else:
        char_count[i] = 1
print(char_count)

#use for loop and print only even numbers 
#even numbers  upto 20
#dont write even number logic 
# range(start,stop,step)

for i in range(2, 21, 2):
    print(i)

#Reverse of the sequence
for i in range(21,2,-2):
    print(i)

#while loop ----> 
#syntax :

#while condition:
#   statements

#Examples:

i = 1

while i<=5:
    print(i)
    i +=1

#infinity loop 
#while True:
#   print("run forever")


#sum of the numbers ---> using while
# do sum until the input is 0
'''
num = input() 5
total = 0

while num != 0:
    total +=num
    num = input()


'''
total = 0
num = int(input("Enter a number (0 to stop): "))
while num != 0:
    total += num  
    num = int(input("Enter a number (0 to stop): "))
print("The total sum is:", total)