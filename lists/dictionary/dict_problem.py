#problem on dictionary 1
# text ="apple bananna  pineapple straberry  bananna apple"
# find the frequency of the words

text = "apple banana strawberry pineapple banana apple"
words = text.split()
freq ={}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1
print(freq)

# create a dictionary with employee details now add branch and phone number at a time fetch 
# all the key and values using loops make sure the copy before deleting any pair
#pop the last added pair
# print the pairs without deleting
# solution
'''
employee ={
    "name":"vijaya",
    "rollno":"77",
    "age":"20"
}
employee.update({"Branch":"CSE-AI","Phone":8309624437})
print(employee)
for key,values in employee.items():
    print(key,values)
    employee_copy = employee.copy()
    employee.popitem()
print(employee.popitem())
'''


# problem 2
# group anagram:
# input:["eat","tea","ate","tan","nat","bat"]
#output: [[eat,tea,ate],[tan,nat],[bat]
#solution
words = ["eat tea ate tan nat bat"]
groups = {}
for word in words:
     keys ="".join(sorted(word))
if keys in groups:
        groups[keys].append(word)
else:
    #create a listb
    groups[keys] = [word]
print(list(groups.values()))

#problem 3
# top k frequent elements 
# input [1,1,1,2,2,3]
# k = 2
#output[1,2]
#solution 

n = [1,1,1,2,2,3]
k = 2
freq = {}
for i in n:
    if i in freq:
        freq[i]+=1
    else:
        freq[i] = 1
#sort by the frequency descending
result = sorted(freq,key=freq.get,reverse=True)
print(result[:k])

        
    
