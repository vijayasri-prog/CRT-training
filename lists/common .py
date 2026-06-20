# problem 3
#check the common elements in two lists
a = [1,2,3,4,5]
b = [3,4,5,6,7]
common = []
for i in a:
    if i in b:
        common.append(i)
print(common)
