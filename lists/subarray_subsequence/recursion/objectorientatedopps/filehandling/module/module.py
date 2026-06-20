
'''
Module:
a module is simply a python file containing code

why?
1.large file
2.hard to maintain
3.difficult to reuse

modules:
Reusability
Organization
Readability
Collaboration
'''
import calculate

print(calculate.add(1,2))
print(calculate.sub(19,18))

#Task: create a module named as gretting

import greeting

greet1 = greeting.greet()
print(greet1)

greet = greeting.greet2()
print(greet)

import math
print(math.sqrt(33))
print(math.factorial(5))

import random
print(random.choice("Anas"))


'''
import os
print(os.getcwd)




#change the name(rename)
os. 



'''
# task : display all the files in a dictionary 
import sys
print(sys.version)
print(sys.exit())
print(sys.path())



