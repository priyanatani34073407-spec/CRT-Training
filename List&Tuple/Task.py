'''
task: create a list with 5 best friends 
1.add a new frnd just introduced
2.remove 2  frnds just had a fight 
3.add 3 close frnds at a single time
4.sort the frnds in alphabetical order
5.delete the frnd at index 5
6.copy the frnds list in a new list 
7.then perform clear previous list 

'''
frnds = ["Minni","chinnu","chintu","sai","lucky"]
print(frnds)
frnds.append("Sunny")
print(frnds)
frnds.remove("Minni")
frnds.remove("lucky")
print(frnds)
frnds.extend(["Yamini","Shanmukh","Priya"])
print(frnds)
frnds.sort()
print(frnds)
frnds.pop(5)
print(frnds)
friends=frnds.copy
frnds.clear()
print(frnds)
print(friends)

