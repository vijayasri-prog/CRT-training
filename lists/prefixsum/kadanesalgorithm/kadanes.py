''' 
kadane's algorithm : max sub arrays problems
a = [2,-1,3,-2,4]
find the contigious sub array with max sum


subarrays           sum
[2]                   2
[2,-1]                1
[2,-1,3,]             4
[2,-1,3,-2]            2
[2,-1,3,-2,4]           6

kadane's algorithm main idea 
at every element we decide:
two choices:
1. continue the previous subarray
                (or)
2. start a new subarray
current_sum = -5
next_element = 10
-5+10 = 5 #discarding the previous (-ve)
next = 10

 # example 
 arr = [2,-1,3,-2,4]
 current_sum = 2
 max_sum = 2
 
 index:1
 -1 
 choice-1: extend the array 
   2+(-1) = 1
 choice-2: start a new array
 -1 
 index : 2
 
current_sum formula = max(a[i],current_sum+arr[i])
max_sum = max(max_sum,current_sum)
'''
a = [2,-1,3,-2,4]
current_sum =a[0]
max_sum = a[0]
for i in range( 1,len(a)):
    current_sum = max(a[i],current_sum + a[i])
    max_sum = max(max_sum,current_sum)
print(max_sum)

# problem 4
# A cricket player gains or loses points in each match
#positive -> won points
# negative -> lost points
# the coach wants to find the longest continuous winning streak with maximum performance


# solution 
a = [-2,4,-1,5,-3,2]
current_sum =a[0]
max_sum = a[0]
start = 0
end = 0
temp_start = 0
for i in range(1,len(a)):
    #either starting a new sub array or extending 
    if a[i] > current_sum +a[i]:
        current_sum = a[i]
    #new possible starting index
        temp_start = i
    else:
        current_sum = current_sum+ a[i]
        # update the maximum
        if current_sum > max_sum:
            max_sum = current_sum
        # save the index values
        start = temp_start
        end = i
print(max_sum)
print(start)
print(end)
print(a[start:end+1])
        
# problem 5
#maximum product subarray
# input [2,3,-2,4]
# output: 6

    
    
    


    
    
