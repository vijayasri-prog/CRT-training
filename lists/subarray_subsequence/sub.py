'''
sub arrray : it should have a continuity
derived from continuous part 
[1]
[1,4] wrong
[4,5,6]----> yes 
# sub sequence : where the elements are skipped and doesnt have a continuity
select any elements 

concept            subarray           subsequence

continuity           yes                   no
skipping allowed      no                    yes
derived order        continuous              sel

ex : [1,2,4,5,6,7,9,11]
subarray: [1,2,4]
subarray: [4,5,6,7]

subsequence:[1,2,4,5]

'''
'''
# ex: problem 1 

n = int(input())
a = list(map(int,input("Enter the elements").split()))
k = int(input())
'''
'''
1. 2 1 5 --->8
2. 1 5 1---->7
3. 5 1 3---->9
4. 1 3 2 ----> 6
'''
max_sum = 0
for i in range(n-k+1):
    sum = 0
    for j in range(i,i+k):
        sum += a[j]
    max_sum = max(max_sum,sum)
print(max_sum)
'''
'''
 slicing window approach
 # previous_sum(-outgoing)+incoming element ---> formula for slicing window approach
#sliding window approch
arr=[2,1,5,1,3,2]

2+1+5=8
1+5+1=7
5+1+3=9
1+3+2=6

Window = 1
2 1 5  = 8
outgoing = 2
incoming = 1

next_window = 8-2+1 = 7
            = previous_sum(-outgoing)+incoming 
            
window = 2
1 5 1 = 7
outhoing element = 


brute force      vs      sliding window 
2+1+5                 windows_sum = previous_sum(-outgoing)+incoming  

 '''
 
n = int(input())
a = list(map(int,input("Enter the elements").split()))
k = int(input())
windows_sum = sum(a[:k])
max_sum = windows_sum
for i in range(k,n):
    windows_sum = windows_sum - a[i-k] + a[i] #previous_sum(-outgoing)+incoming element
    if windows_sum > max_sum:
        max_sum = windows_sum
print(max_sum)
'''     
         
# problem on subarrays
# find the first continuous subarray whose sum equals to the target
# ex : [1,4,20,3,10,5] # index values 0 1 2 3 4 5
# target = 33
# output = [20,3,10]
# constraints: continuous subarray
#1. elements should be adjacent
# 2. elements should not skipped 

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
    

   
    

    
    
           
           

       




     

    


    
    
    