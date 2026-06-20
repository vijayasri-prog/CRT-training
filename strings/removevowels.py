# remove the vowels from the string
string = input("Enter the string")
result = ""
for ch in string:
    if ch.lower() not in["a","e","i","o","u"]:
      result = result+ch
print(result)
    
    
    
