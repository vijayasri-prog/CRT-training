#create a list of squares 
# input 

# logic flow   create an empty list:
#                    |
#                   transversal original list
#                      |
#                     append the squares of each number
#                         |
#                    append(i**2)
a = [1,2,3,5]
squares =[]
for i in a:
    squares.append(i*i)
print(squares)
    
