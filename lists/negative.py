# problem 5
#  move all the negative numbers to the left
# given a list of integers,move all the negative integers to the beginning of the list
# note : maintain the order
# input: [1,-2,3,-4,5]
# output: [-2,-4,1,3,5]

n = int(input())
a = list(map(int,input("enter the values").split()))
negative = []
for i in a:
    if i<=0:
        negative.append(i) # append is a function/ keyword to insert the elements in a empty logic#
positive = []
for i in a:
    if i >=0:
        positive.append(i)
result = negative + positive
print(result)


# another approch 
#