#find the smallest even  number in a list
#

n = int(input())
a = list(map(int,input("enter the value").split()))
smallest = None
for i in a:
    if i%2==0:
        if smallest is None or i<smallest:
            smallest = i
if smallest is not None:
    print(smallest)
     
        
