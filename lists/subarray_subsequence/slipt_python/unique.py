# problem 1 
# given a 


arr = [1,5,7,-1,5,1]
target = 6

# 1+5 = 6 pair(1,5)
# 7+(-1) = 6 pair(1,7)
# 5+1 = 6 pair(5,1)

#count(pair)2
# solve the problem with two pointer

n = int(input())
a = list(map(int,input().split()))
k = int(input())

a.sort()
left = 0
right = n -1
unique_pairs = set()

while left < right:
    current_sum = a[left]+a[right]

    if current_sum == k:
        unique_pairs.add((a[left],a[right]))
    
        left = left+1
        right = right-1
    elif current_sum < k:
        left = left + 1

    else:
        right = right - 1
print(len(unique_pairs))