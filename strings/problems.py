'''
check whether a character is alphabet or not
#read the character 
A-z--->65 - 90 #chr(ch) ---> convert integer to string
a-z--->97 - 122 #ord(ch)---> convert string to integer

'''
ch = (input("Enter the character"))
ascii = ord(ch)
if(65<=ascii <=90) or (97<=ascii <=122):
    print("alphabet")
else:
    print("Not an alphabet")

