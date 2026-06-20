# problem 2
# find the difference between largest and smallest number in a list

n = int(input("enter the element"))
a = list(map(int,input("enter the values").split()))
largest =a[0]
smallest =a[0]
for i in a:
    if i> largest:
        largest = i
    if i< smallest:
        smallest = i
difference = largest-smallest
print(difference)