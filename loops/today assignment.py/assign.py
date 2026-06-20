#problem1 
# during a school event , students clap after every performance


# taking input from the user 
N = int(input())
# read the clap count
claps = list(map(int,input().split()))
#find total claps
total_claps = sum(claps)
average_claps = total_claps // N 
#print output
print("Total claps:",total_claps)
print("Average claps:",average_claps)



#problem2 
battery = int(input())
usage = int(input())
hours = 0
while battery > 20:
    battery = battery - usage 
    hours = hours + 1 
print("Hours:" , hours)
print("battery left:", battery)

#problem statement3
T = int(input())
if T % 3 == 0 and T % 5 == 0:
    print("Lucky ticket")
else:
    print("Not lucky")
    
    
#problem statement 5 
G = int(input())
