'''
what is set?
set is a collection of unordered unique elements 
-> unordered
-> unique(never allows duplicates)
-> fast searching-->0(1)
why we use sets ?
-> duplicates removal 

how to create a set?
numbers = {1,2,3,4,5}
print(numbers)
# set is a unordered 
there is no fixed indexing

'''
numbers = {1,2,2,2,3,5,4,6,5,3}
print(numbers)

num = [1,2,3,3,4,4,5]
unique = set(num)
print(unique)
numbers.add(10)
print(numbers)

# 1st way --> create
num = {1,2,3,4,5}

#2nd way ---> create
s = set([1,2,3,4,5])

#empty set creation
# s = set()

# add of elements in a empty set 
# s.add()

#multiple elements:
#s.update([2,3,4,5,6])
#print(s)

# removing the element
# s.remove()
#print(s)

# discard: it gives the none instead of gives the error

#pop(): deletes the random element
#s.pop()
# clear(): clear all the elements

'''
what is hashing?
hashing will convert data into the unique hash values
which is stored in the hash table

python uses:
1. hash tables
2. hash functions

1. hashing : unlike linear search it directly jumps to the target/ location
ex set = {1,2,3,4,10}
hash(10)

search,insert,delete-->0(1)

set operations:
1. union---> denotes by |
2.intersection--> denotes by &
3. difference---> denotes by -
ex = a{1,2,3,4,5}
     b {2,3,4,5,7} # for union there is a bulitin function also union()
    print(a|b)
    a.union(b)
ex = a{1,2,3,4}
    b ={3,2,6,4}
    print(a&b)
    a.intersection(b)  # for intersection there is a bultin function also intersection()
ex =  a{1,2,3,4,5}
      b{2,3,4,5,6}
      print(a-b)
      print(a.difference(b)) # for difference there is built in function also use difference()
      
# symmetric difference 
ex = a {1,2,3}
     b {2,3,4}
     print(a^b)
     print(a.symmetric_difference(b)) # for symmetric difference there is a built in function also use .symmetric_difference()
    
# subset  and subset 
ex = a{1,2}--> subset of b
      b{1,2,3,4}---> super set of a
      print(a.issubset(b)) # bulitin function
      prince(b.issuperset(a))  $ bulit in function
# frozenset : immutable version of set
# cannot add
# cannot delete
# cannot update

fs = frozenset([1,2,3,4,5]) 

feature             list            tuple           dictionary          set
ordered              yes              yes            no                   no
mutability           yes             no              both                 yes
allow duplicates      yes             yes            keys:no values: yes   no
indexing              yes             yes              no                   no

can I store list inside the set ?
we cant store 
1.list
2.dict
3. set 
 # task create a list  with squares of a number then converts the list with squares of a number to set
 try to repeat the squares two times 
 add the multiplies of 2 to the same set at a single time 
--> separate set with 2 different sets 
multiples of 2 
squares 
now perform all the set operations on both 
numbers = [1,2,3,4,5]
squares = set()
for num in numbers:
    squares.add(num**2)
print(squares)

 

'''
# find the  length of  longest consecutive sequences 
# input : [100,4,200,1,3,2]
# output : [4]
n = [100,4,200,1,3,2]
len =set(n)
longest = 0
for i in len:
    if i in n:
        len =len(n)+1      
    else:
        len = 1
print(len)
        
        