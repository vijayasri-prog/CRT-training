# problem 1: 
# given a list of integers,find the sum of all elements in the list
# solution:

n = int(input())
a = list(map(int,input("Enter the elements").split()))
total = 0
for i in a:
  total +=i
print(total)


# problem2:
# given a list of integers , count how many even numbers are present
# solution:

n = int(input())
a = list(map(int,input("Enter the elements").split()))
count = 0
for i in a:
  if i%2==0:
    count +=1
print(count)


# problem 3:
# given a list of integers ,print the largest element in the list without using sort()
# solution:

n = int(input())
a = list(map(int,input("Enter the elements").split()))
largest =a[3]
for i in a:
  if i > largest:
    largest = i
print(largest)

# problem 4 
# given a string reverse a string
# solution:
s = input()
print(s[:-1])


# problem 5 
# given a list and a integer x , count how many times x appear in the list 
# solution:

n = int(input())
a = list(map(int,input("Enter the elements").split()))
x = int(input())
count = 0
for i in a:
  if i== x:
    count +=1
print(count)


# problem 6 
# given an array representing heights of bulidings calculate how much rain water can be trapped between the bulidings after the raining use the two pointers approch
# solution








# problem 8
# Given a sorted array and a target value K, find the pair whose sum is
#closest to K. Use the Two Pointers approach.
# solution:
n = int(input())

arr = list(map(int, input().split()))

k = int(input())

left = 0
right = n - 1

min_diff = float('inf')
best_pair = ()

while left < right:

    current_sum = arr[left] + arr[right]

    diff = abs(k - current_sum)

    if diff < min_diff:
        min_diff = diff
        best_pair = (arr[left], arr[right])

    if current_sum < k:
        left += 1
    else:
        right -= 1

print(best_pair[0], best_pair[1])


#problem 7 
#You are given two sorted arrays. Merge them into a single sorted
array using the Two Pointers technique.
# solution
n = int(input())
arr1 = list(map(int, input().split()))

m = int(input())
arr2 = list(map(int, input().split()))

i = 0
j = 0
merged = []

while i < n and j < m:
    if arr1[i] <= arr2[j]:
        merged.append(arr1[i])
        i += 1
    else:
        merged.append(arr2[j])
        j += 1

while i < n:
    merged.append(arr1[i])
    i += 1

while j < m:
    merged.append(arr2[j])
    j += 1

print(*merged)
