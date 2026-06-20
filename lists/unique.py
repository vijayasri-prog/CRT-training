# problem 4 
# print the unique elements , elements which appears only once
# input [1,2,2,3,4,4]

n = int(input())
l = list(map(int,input("Enter the values").split()))
count = 0
for i in l:
    if l.count(i)==1:
        print(i,end=" ")