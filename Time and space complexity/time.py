'''
you are given with the two programs where it is generating the same output 
Now will you decide which one to use?
1. faster program
2. less memory
3. efficient

#Algorithmic complexity-- efficiency
two types
1. Time complexity: faster results in gooogle

2. space complexity: 
          eg mark- zuckerberg -->css 20kb
           /             \
           A = 19kb       B = 18kb
            10lpa            13lpa

Time complexity? # input size is increases time complexity also increases
timt complexity measures how running time grows as the size of input
#-- Techniques to measure time complexity 





'''
# stop watch method techinique one
import time
start = time.time()

for i in range(1,101):
    print(i)
    
print(time.time()-start)
'''
#problems in above techniques
1. different syestems different time
2. different compliers/different interpreteres
3. background apps effect time
4. it depends on internet/cpu/gpu/affect the performance
'''
#technique-2 counting the num of operations in your program

#not measures the time in seconds but counts the num of operations

def c_to_f():
    return c*9/5+32
#mul = 1
#division = 1
#addition = 1 operations = 3

#example-2

def mysum():
    total = 0
    for i in range(x+1):
        total = total + i
    return total 

 # x = input 
 # 1+2x 
 
 
 #3.technique --> order of growth
 '''
 Notations:
 Asymptotic notations
 1. big oh 0(): calculate the upper bound(worst time complexity)
 2 omega notation: best case complexity
 3. thetha : avg case complexity 
 #example : linear search
 
 arr  = [1,2,3,4,5,6,7]
 arr[0] == target # best case 
 arr[4] == target # avg case
 arr[last] == target # worst case complexity
 
 
 big oh: worst time growth
 focus:
 1. measuring the scalability
 2. machine independent
 3. focuses on growth
 4. ignores the hardware
 rules in big oh :
 1. additive constrant (remove)
    #1+2n-->2n
 2. multiplicative constrant (remove)
    #2n--->n
    time complexity--> o(n)
 space complexity 
 a = 10
 b = 20
 c = a+b
 
 #eg for i in range(1,101):
 
0(n)
        for j in range(i):
        print(i)



 '''
'''


#equation: n^2+n+10 ---> n^2+10




#practice: 
n^2+100000+3^1000
#2. log(n)+n+4
o(n)




#complexity classes

1 constant time -->o(1)

same time always
arr = [10,20,30]
arr[i]
--> input increases and time stays constant 
2. linear time complexity  denoted by o(n)
for i in arr:
     print(i)
#grows along with input

3. quadratic time --->o(n^2) 
mostly in nested loops 

nested loops:
for i in range(1,n+1):
 for j in range(i):
 print(i)
 
 #outerloop runs n times and inner loop runs n time with outerloop
 4. algorithmic time---> o(log(n))
 
 best example:
 binary search: 
 
 arr = [1,6,8,3,7,10]
 arr = [1,3,6,7,8,10]
 n/2
 #large input: smaller growth 
 #very efficient 

5. linearitimic --->o(n log(n))
#better than quadratic
#used in industry

6. exponential:-->o(2^n)
very slow not much used 
example: recursive fibonacii
very dangerous for large input

while n>1:
   n = n//2
   
#loop dividing 2 --->O(log(n))


#space complexity: measures memory used by the algorithm

1. input space
2. auxilary space

example:
a = 10 
b = 20 

constant space ---> O(1)

example-2 

arr = [0]*n

linear space---> O(n)



 
'''