# replace the negative numbers with zeros

a = [1,-2,8,5,-7]
for i in range(len(a)):
    if a[i] < 0:
      a[i] = 0
print(a)