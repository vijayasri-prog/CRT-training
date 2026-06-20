# problem 14
# find the average of the numbers in a list
# note take the input from the user

n = int(input())
a =list(map(int,input("enter the number").split()))
total = 0
for i in a:
    total += i
average =total/n
print(average)

            

