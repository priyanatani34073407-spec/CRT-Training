'''
problem-9
create a list of squares :
input = [1,2,3,4]
output=[1,4,9,16](new list)
logic flow:
                create a empty list
                       |
                Traversal original list
                       |
                append the squares of each number
                       |
                    append (i*i)
'''
a=[1,2,3,5]
squares =[]
for i in a:
    squares.append(i*i)
    print(squares)