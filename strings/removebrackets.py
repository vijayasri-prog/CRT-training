# 6 remove brackets
# ex input: (a+b)*{c+d}
#    output: a+b*c+d

n = input("enter the value")
for ch in n:
    if ch not in "(){}[]":
        print(ch, end="")
        
