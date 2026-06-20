# pattern problems
# taking input from the user
ch = 65
n = int(input("enter the input:"))
for i in range(1,n+1):
    for j in range(i):
          print(chr(ch),end=" ")
          ch+=1
    print()    
          
          #chr is function that print asci value
    

# another problem 
# odd number triangle
n= 4
for i in range(1,n+1):
    odd = 1
    for j in range(i):
          print(odd,end=" ")
          odd +=2
      
    print()
    
    
# practice try even numbers
#n = 4
#for i in range(1,n+1):
      
    #  for j in range(i):
          #  print(even,end=" ")
          #  even +=2
     # print()
# 3. spacing problem
# spaces and stars
n = 5 
for i in range(1,n+1):
     print(" " * (n-i) + "*" * (2*i-1))
     
     
# another method same problem
n = int(input())
for i in range(1,n+1):
      for j in range(n-1):
            print(" ", end="")
      for k in range(i):
            print("*",end=" ")
      print()      
      
 
 
 

            
  
     

      
            
      

    
        
