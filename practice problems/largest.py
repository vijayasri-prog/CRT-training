#largest of 4 numbers
#1.logical operaters and conditionals

#taking input from users
a = int(input("Enter the first number"))
b = int(input("Enter the second number"))
c = int(input("Enter the third number"))
d = int(input("Enter the fourth number"))
if a >= b and a >= c and a>= d:
    print("a is larger")
elif b>= c and b>=a and b>=d:
    print(" b is greater")
elif  c>= d and c>= b and c>=a:
    print("c is bigger ")
elif d>= a and d>= b and d>=c:
    print("d is largest")
    

#pesudo code
      





# It will not excuse

#short circuit evaluation

if True or 10/0:
    print("safe")
    
#No error and printers safe

if True:
    print("hello")
    
    
    
    
    
    #divisible 5 
    #Taking the input from user
    a = int(input("Enter the number"))
    if  (a % 5 == 0):
       print("divisible")
    else:
        print("not divisible")
        
        
        
        
        #leap year ---