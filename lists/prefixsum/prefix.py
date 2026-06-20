''''
prefix sum: one of the important technique used to solve sub array problems
1. fast range queries
2. optimisation
3. sliding window's alternative
4. sub array problems
5. competitive programming
it reduces the repeated calculations and improves the time complexity 

what is prefix sum?
prefix sum stores the cumulative sum of the elements from beginning of the array 
to every index

arr =[a0,a1,a2,a3...]

then 
the prefix[i] = arr[0]+arr[1]+...arr[i]
'''
# example problem 
arr = [2,4,1,7,3]
#find the sum of index 1 to 3

arr = [2,4,1,7,3]
sum = 0
for i in range(1,4):
    if i in arr:
        sum += arr[i]
print(sum)

# prefix sum-->
# find the sum of 1to 3 index
# a = [2,4,1,7,3]
# calculate the prefix:
# index      arr[i]          prefix[i]
# 0             2               2
# 1             4               2+4 = 6  previous index + current index
# 2             1                 6+1 = 7
# 3              7                  7+7= 14
# 4               3                    14+3=17
# prefix[i] = [2,6,7,14,17]
# prefix[0]= 2 sum from 0 to 0
# prefix[1] = 6 sum from 0 to 1
# prefix[2] = 7 sum from 0 to 2
# prefix[3] = 14 sum from 0 to 3
#.....
# prefix sum formulae
# sum= prefix[R]-prefix[l-1]

#ex : find the sum from 1 to 3
# R = 3
# L = 1
# sum = prefix[3]-prefix[0]
# sum = 14 -2 = 12
# special case:
# if l ==0
# sum = prefix[R]

# find the sum of 1 to 3
# calculate the prefix sum
# prefix[i] = prefix[i-1]+arr[i]
a = [2,4,1,7,3]
n = len(a)
prefix = [0]*n
prefix[0] = a[0]
for i in range(1,n):
    prefix[i] = prefix[i-1]+a[i]
print(prefix)
R = 3
l = 1
if l ==0:
    sum = prefix[R]
else:
    sum = prefix[R]-prefix[l-1]
print(sum)


# find the multiple range queries 
# 1-4 
# 2-5
# 0-3
a = [2,4,1,7,3,9]
n = len(a)
prefix = [0]*n
prefix[0] = arr[0]
for i in range(1,n):
    prefix[i] = prefix[i-1]+a[i]
    queries = [(1,4), (2,5), (0,3)]
print(prefix)
for l,R in queries:
    if l == 0:
            sum = prefix[R]
    else:
            sum = prefix[R]-prefix[l-1]
    print(sum)
            

#  problem 3
# find the equilibrium index using prefix sum 
# a = [1,3,5,2,2]
n = len(a)
prefix = [0]*n
prefix[0] = a[0]
for i in range(1,n):
    prefix[i] = prefix[i-1] + a[i]
    sum = prefix[-1]
for i in range(n):
    if i == 0:
            left_sum =0
    else:
            left_sum = prefix[i-1]
            right_sum = sum -prefix[i]
    if left_sum == right_sum:
      print("equilibrium index",i)
      break
    
    

