#problem 11
# sort the binary array:
# input: [1,0,0,1,1,0,1]
# output: [0,0,0,1,1,1,1]
n = int(input())
arr = list(map(int,input("Enter the value").split()))
left = 0
right = len(arr)-1
while left < right:
a.sort() = arr[left],arr[right]= arr[right],arr[left]
