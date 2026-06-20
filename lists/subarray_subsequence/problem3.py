# problem 3 
# find the lenght of longest continuous subarray that contains no repeating elements
# example: 
# input[1,2,3,1,2,3,4] # indexces 0 1 2 3 4 5 6
#output : [4]
# example : substring
# input : ["abcabc"]

# solution
n = int(input())
a = list(map(int,input().split()))
len = 0
for i in range(n):
    unique_elements = set()
    for j in range(i,n):
        if a[j] in unique_elements:
            break
        else:
            unique_elements .add(a[j])
    len = max(len,j-i+1)
print(len)

# problem on sliding window
n = int(input())
a = list(map(int,input().split()))
left = 0 
right = 0
length = 0
for i in range(n):
    seen = set()
while a[right] in seen:
    seen.remove(a[left])
    left +=1
    seen.add(a[right])
    length = max(length,right-left+1)
print(length)


       

    



    
        
        
    
    