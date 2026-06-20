# problem 10
# check an array is palindrome using two pointers approach

# solution
n = int(input())
arr = list(map(int,input("Enter the value").split()))
left = 0
right = len(arr)-1
palindrome = True
while left < right:
    if arr[left]!=arr[right]:
        palindrome = False
        break
    left +=1
    right -=1
if palindrome:
    print(palindrome)
else:
    print(not palindrome)