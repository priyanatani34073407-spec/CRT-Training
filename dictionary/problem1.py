'''
text = "apple banana pineapple strawberry banana apple"
find the freq of the words ?
print dictinory
output:{'apple':2,'banana':2,'pineapple':1,'strawberry':1}

'''
text = "apple banana pineapple strawberry banana apple"
words = text.split()
freq = {}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1
print(freq)

