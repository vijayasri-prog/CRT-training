#leap year 
year = int(input("Enter the year:"))

#leap year conditions:

if (year % 400 == 0) or (year % 4 == 0) and year % 100 != 0:
#print the leap year
    print("leap year")
else:
    print("not leap year")