#4 problem
#remove all characters except alphabets
'''
ex input:hel123@10"
    output: hello
    
logic flow: 
         1 traversal over the string
         2 keep only the alphabets
'''
n = input("Enter the string")
for ch in n:
    if ch.isalpha():  #isalpha is used to remove combination of numbers with the strings 
        print(ch,end="") #isalpha is also give true and false statements 
