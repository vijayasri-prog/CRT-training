# problem 2  toggle each character 
# logic flow:
'''
1. traverse each character
2. if uppercase--> convert to lower
3. else lowercase--> uppercase
'''
#

# another try 
s = input("enter the string")
n = ""
for ch in s:
    if ch.isupper():
        n += ch.lower()
    else:
        n += ch.upper()
print(n)
