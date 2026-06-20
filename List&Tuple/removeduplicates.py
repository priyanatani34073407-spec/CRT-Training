a = [5,6,1,7,7,8]
a.remove(7)
print(a)


#or


a = [5,6,1,7,7,8]
result=[]
for i in a:
    if i not in result:
        result.append(i)

print(result)