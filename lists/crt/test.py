'''
nums = [-1,0,1,2,-1,-4]
result: -1 0 1
          -1 -1 2
two pointer approach   # when two pointers loop is while
first we sort the array
nums = [-4,-1,-1,0,1,2]
         0  1  2 3 4 5 
         
'''
n = int(input())
nums = list(map(int,input()).split())
nums.sort()
for i in range(n-2):
        #skip the duplicates
    



