'''
A university wants to automate student 
result procesing
the program should accept
1.marks of 5 subjects
2.raise exception
if 
1.marks are negative
2.marks exceed 100
3.non-numeric input
4.calculate average and grade
rules:
avg >= 75 --> distinction
avg >= 60 --> firtclass
avg >= 40 -->pass

'''
class Marks(Exception):
    pass
class MarksAreNegative(Marks):
    pass
class MarksExceeded(Marks):
    pass
class NonNumericInput(Marks):
    pass
marks_list = []
try:
    for i in range(5):
        mark = input("Enter the marks: ")
        try:
            mark = int(mark)
        except ValueError:
            raise NonNumericInput("Only numbers are allowed")
        if mark < 0:
            raise MarksAreNegative("Marks cannot be negative")
        if mark > 100:
            raise MarksExceeded("Marks cannot exceed 100")
        marks_list.append(mark)
    avg = sum(marks_list) / len(marks_list)
    print("Average =", avg)
    if avg >= 75:
        print("Grade: Distinction")
    elif avg >= 60:
        print("Grade: First Class")
    elif avg >= 40:
        print("Grade: Pass")
    else:
        print("Grade: Fail")
except Marks as e:
    print("Error:", e)

#or
#In Functions 
