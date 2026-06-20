'''
Top k frequent elements
input[1,1,1,2,2,3]
k = 2
output=[1,2]
'''
n = [1,1,1,2,2,3]
k = 2
freq = {}
for num in n:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
#sort by the frequency descending
result = sorted(freq,key=freq.get,reverse=True)
print(result[:k])

'''
sorted_freq = sorted(freq.items(),key=lambda x:x[1],reverse=True)
result = []
for i in range(k):
    result.append(sorted_freq[i][0])
print(result)

'''