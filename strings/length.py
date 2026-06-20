# find the length of the string without using len()
'''
work flow:
   1 . intialise a count = 0 
              |
    2. traverse the string
              |
    3. increament the counter for each char
               |
    4. print(counter)
   
'''
string = input("enter the string")
count = 0 
for ch in string:
    count = count+1
    print("lenght:", count)
    
