# problem on subarrays
# find the first continuous subarray whose sum equals to the target
# ex : [1,4,20,3,10,5] # index values 0 1 2 3 4 5
# target = 33
# output = [20,3,10]
# constraints: continuous subarray
#1. elements should be adjacent
# 2. elements should not skipped 
'''
n = int(input())
a = list(map(int,input("Enter the elements").split()))
k = int(input())
found = False # found is a flag variable
max_sum = 0
for i in range(n):
    current_name = 0
    for j in range(i,n):
       current_name = current_name + a[j]
       if current_name==k:
           print(a[i:j+1])
           found = True
           break
    if found :
        break
if not found:
    print("no subarray found")
    
'''   

# sliding window approach
a = [1,4,20,3,10,5] # index values 0 1 2 3 4 5 
target = 33
left = 0
current_sum = 0
for right in range(len(a)):
    current_sum = current_sum +a[right]
while current_sum >target:
    current_sum = current_sum - a[left]
    left = left + 1
    if current_sum == target:
      print(a[left:right+1])
      break
   
