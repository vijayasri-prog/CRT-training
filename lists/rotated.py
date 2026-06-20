# problem 7
# given a list of integers and a value k rotate the list to the left by k positions 
# solution
n = int(input())
a = list(map(int,input("enter the values").split()))
k = int(input())
k = k%n
rotated = a[-k:] + a[:-k]
print(rotated)


# another method 
n = int(input())
a = list(map(int,input("Enter the values").split()))
k = k%n
for i in range(k+1):
    first = a.pop(0)  # pop is method for deletion of elements
    a.append(first) # first element remove 
print(*a)