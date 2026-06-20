# assignmebt problems 
#1. problem statement : A digital display system 
'''
print a stair case pattern using binary digits (0,1)
here input = 5 

'''


# solution 
n= 5 
for i in range(1,n+1):
    for j in range(i):
        if j % 2==0:
            print(1,end=" ")
        else:
            print(0,end=" ")
    print()
    
    

# another problem 
# zig zag problem


n = 5
for i in range(1,6):
    if i % 2!=0:
        for j in range(j,0-1):
            print(j, end="")
    else:
       
            
    
