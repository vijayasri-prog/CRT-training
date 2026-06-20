#problem statement

#calculate the electricity bill using the conditions:
#1 first 100 unit --->5/units
#2 next 100 units --->7/units
# 3 above 200 units ---> 10/units


#taking input from users
units = int(input("Enter the units"))
if units <= 100:
#bill for the first 100 units
  bill = units*5
elif units <= 200: