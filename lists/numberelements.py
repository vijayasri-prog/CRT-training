# problem 17
# find the number of elements greater than average count

n = int(input("Enter the value"))
a = list(map(int,input("enter the value").split()))
sum = 0
for i in a:
    sum = sum+i
average = sum/n
print(average)
count = 0
for i in a:
    if i > average:
        count+=1
print(count)


# another method 
# total = sum(a)
n =int(input("enter the elements"))
a = list(map(int,input("enter the value").split()))
total = sum(a)
for i in a:
    print(sum)
average = total|n
count = 0
for j in a:
    if count > average:
        count = count+1
print(count)
        
        