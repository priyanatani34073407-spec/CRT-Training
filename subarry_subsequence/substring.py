'''
find the longest substring without repeating any character
Example:
input:"abcabcbb"
output:3 ---> abc

'''

a = "abcabcbb"
left = 0
right = 0
length = 0
for right in range(len(a)):
    seen = set()
    while a [right] in seen:
        seen.remove(a[left])
        left+=1
    seen.add(a[right])
    length = max(length,right-left+1)
print(length)

