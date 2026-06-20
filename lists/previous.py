# problem1 print the elements greater than previous
# input: 2,5,3,8,6
# check each and every element is greater than the previous element
n = int(input("enter the elements"))
a = list(map(int,input("enter the values").split()))
result = 0
for i in range(1,n):
     if a[i]>a[i-1]:
       print(a[i],end=" ")


       
       

    

