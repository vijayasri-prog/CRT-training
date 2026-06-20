# problem 3 
# find the absolute difference between first and last element in a list
# input: [10,25,-30,-40]
n = int(input())
l = list(map(int,input("Enter the values").split()))
difference = abs(l[0])- abs(l[-1])
print(difference)

