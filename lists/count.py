# problem 2
# count the multiples of 3
n = int(input("Enter the elements"))
l = list(map(int,input("Enter the values").split()))
count= 0
for i in l:
    if i%3 ==0:
        count += 1
print(count)
