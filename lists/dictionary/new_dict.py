'''
what is dict?
list ---> collection of ordered elements
mutable ---> can be modified
tuple ---> collection of ordered elements but tuple is fater than list
immutable ---> can't be modified
dict : collection of key value pairs --> it is denoted by {}
  key: value  # here keys are immutable 
  77 :"vijaya" # values are mutable
  dict{}
   dict is a mutable can be modified and 
   # dict doesnt allows duplicates of keys 
   # in dict values can be duplicates
   # in dict there is no fixed indexing
   # searching is very efficient in dict : 0(1)
   # dict uses hashing technique to search hence 0(1)
   why we use dict ?
   1. labels 
   2. properties
   3. mapping the relationships
  #creation of dictionary:
  student = {
      "name" : "vijaya"
      "rollno" : 77
      "age" : 20
  }
  
  dict can be created in no of ways 
  # 2nd method 
  student = dict(name = "Ramya",
                Age =21, branch = "CSE") # dict is a function here 
 print(student)
 
 # 3rd method : empty dict
 data = {}

    Feature                    list                   dict
    ordered                     yes                     no
    access(indexing)            yes                     keys no
    arr[0]                      yes                     student["keys"]
'''
#example problem
employee ={}

employee["Name"] = "lokesh"
employee["Age"] = 21
print(employee)

#update the value
employee["Age"] = 24
print(employee)

#delete the value
employee.pop("Age")
print(employee)

# 2nd method for delete 
del employee["Rollno"]
print(employee)

#keys()---> return all the keys in the dictionary
#values()---> return all the values in the dictionary
# items()---> returns all the items in the dictionary
#get()---> access the elements in the dictionary 
#.get ---> if elements doesnot in the dictionary it gives none instead of giving error
#update --> update method give flexibility we can add multiple elements at a time
# ex student.update({"branch":"ai","college":"chalapathi","age":20})
# print(student)
#popitem---> removes the last inserted pair
# ex student.popitem()
# print(student)

#looping on dictionary
'''
for i in employee:
    print(i)
#iterating on values:
for value in employee.values():
    print(value)
for keys,value in employee.items():
    print(keys,value)
'''

#nested dictionaries : dict inside dict
'''students = {
    "s1":{
        "Name":"rajesh",
        "Branch":"AI"
    
    },
    "s2":{
        "Name":"vijay",
    }
}

#can i store list inside the dict?
student = {
    "name":"vijaya",
    "marks":[20,31,44,77]
}

print(student)

#you can store multiple dictionaries inside a list
'''
student[
    {"name":"rajesh","Branch":"cse"},
    {"name":"praful","branch":"AI"},
]
'''
'''
student[0]["name"]
'''
'''

#dictionary comprehension
#{key:value for variable in iterable}
# squares = {X:X*X for x in range(1,11)}
#print(squares)


#keys : rules 
'''
int ---> yes
string --> yes
tuple ---> yes 
list ---> no
dictionary --> no
 student={
     1:"vijaya",
     "roll": 77
     (1,2)
 }

'''
'''
copy()
#shallow copy()


student = {
    "name":"Manish",
    "rollno"::8
}


b = student.copy()
print(b)

student["rollno]=9
print(student)
'''

'''
# why dict is faster?
ans : because of hashing dict stores data in hashtable
#time complexity :0(1)
#searching --> 0(1)
#insert,deleting -->0(1)
'''
data = {
    "a" :1,
    "a":2
}
print(data)



    
    