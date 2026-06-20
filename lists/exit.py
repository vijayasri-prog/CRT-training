#problem 10
# check whether the given key exit in the list
# 
b = [10,20,0,40]
key = 10
if key in b:
    print("element is found")
else:
    print("not found")
    
    
# another method 
a = [10,20,30,40]
key = 10 
found = False
for i in a:
    if i == key:
        found = True
        break
if found:
    print("element is found")
else:
    print("element is not found")
    
    