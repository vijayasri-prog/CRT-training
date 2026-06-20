#problem 3 
# product of all the elements in a list

n = int(input("enter the elements"))
a = list(map(int,input("Enter the values").split()))
product =1
for i in a:
    product *= i
print(product)
