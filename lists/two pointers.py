'''
two pointers:

one pointer is start
one pointer is end

operations:
1. swapping 
2. moves towards the center 

arr =[1,2,3,5,7,10,11,15]
      L                R
      L<R # always lessthan R

'''

# example problem: 
# sum of any two digits should be equal to target 
# target = 15

# normal approch
arr =[1,2,3,5,7,10,11,15]
target = 15
n = len(arr)
for i in range(n):
    
    for j in range(i+1,n):
        current_sum = arr[i]+arr[i]
    if current_sum == target:
      print("pair found",arr[i],arr[j])
       
       
       
# two pointers approch
arr = [1,2,3,5,7,10,11,15]
target = 15
left = 0
right = len(arr)-1
while left < right:
    current_sum = arr[left]+arr[right]
    if current_sum == target:
      print("pair is found",arr[left],arr[right])
      
      break
    elif current_sum < target:
        left +=1
    else:
        right -=1
print("no pair found", arr[left],arr[right])
        
    
        