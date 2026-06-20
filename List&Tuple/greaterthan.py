'''
problem:
find the number of elements grater than average
input: [1,2,3,4,5]
avg = 3
output :2


'''
a=[1,2,3,4,5]
sum=0
for i in a:
    sum+=i 
    print(sum) 
avg = sum/len(a)
print(avg)
count=0
for i in a:
    if i > avg:
        count+=1        
print(count)

       


#allternate

total=sum(a)
average = total/len(a)

count=0
for i in a:
    if i > avg:
        count+=1        
print(count)


