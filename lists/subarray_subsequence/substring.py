# find the longest substring without repeating any character
# input: "abcabcbb"
# output: 3 

# solution 

ch = "abcabcbb"
left = 0
right = 0
lenght = 0
seen = set()
for right in range(len(ch)):
    seen = set()
while ch[right] in seen:
      seen.remove(ch[left])
      left +=1
      seen.add(ch[right])
      lenght = max(lenght,right-left+1)
print(lenght)
