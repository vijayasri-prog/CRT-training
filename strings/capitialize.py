#7 probleem 
#capitalize the first and last character of a word
string = input("enter the string")
words = string.split()

result = []
for word in words:
    if len(word)==1:
        result.append(word.upper())
    else:
        new_word =(
            word[0].upper()+
            word[1:-1]+
            word[-1].upper()
        )
    result.append(new_word)
print("".join(result))
        
    