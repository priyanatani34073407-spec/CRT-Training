'''
problem-3
Group anagram:
input: ["eat", "tea", "tan", "ate", "nat", "bat"]
output: [["bat"],["nat","tan"],["ate","eat","tea"]]

'''
text = ["eat", "tea", "tan", "ate", "nat", "bat"]
anagram = {}
for word in text:
    key ="".join(sorted(word))
if key in anagram:
    anagram[key].append(word)
else:
    #create a list b
    anagram[key]=[text]
print(list(anagram.values()))