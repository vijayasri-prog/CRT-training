#problem 6 
#sum of numbers in a string:
#input:hel123o
#output:6

string = input("Enter the value")
sum = 0
for ch in string:
    if ch.isdigit():
        sum += int(ch)
print("sum of digits:", sum)
    
  
    
    
        
    
