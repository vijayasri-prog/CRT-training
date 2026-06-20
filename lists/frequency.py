# find the frequency of the element 
# input:[1,2,2,3,3,3]
# output:[1,2,3]
n = int(input())
a = list(map(int,input("Enter the values").split()))
frequency = {} # dict is a collection of 
for i in a:
    if i in frequency:
        frequency[i] +=1
    else:
        frequency[i] = 1
for i in frequency:
    print(frequency[i],end=" ")
        