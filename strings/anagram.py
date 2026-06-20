#problem 9 
# check the word is anagram 
# anagram is same words using two words
#eg listen ---> silent

word_1 = input("enter the first string")
word_2 = input("enter the second string")
if sorted(word_1)== sorted(word_2):
    print("anagram")
else:
    print("not anagram")

