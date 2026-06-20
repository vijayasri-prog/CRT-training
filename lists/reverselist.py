# problem 9
# reverse an list using two pointers approch
# example 
# input: [1,2,3,4,5]
# output: [5,4,3,2,1]
n = int(input())
arr = list(map(int,input("Enter the values").split()))
left = 0 
right = len(arr)-1
while left < right:
    arr[left],arr[right]= arr[right],arr[left]
    left +=1
    right -=1
print(*arr)