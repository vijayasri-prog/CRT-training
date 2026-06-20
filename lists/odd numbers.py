# problem 14
# find all the odd numbers in a list

a = int(input())
n = list(map(int,input("enter the number").split()))
for i in n:
    if i%2!=0:
        print(i,end=" ")
