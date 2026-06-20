'''
oops
object orientated programming system(oops)
(paradigm)
in oops where programs are organise using objects 
objects contains:
1. data(variables)
2. behaviour(functions/methods)

oop is not only focuses on functions but also real world entities
car -> object 
student -> object

each object here :
will have properties and actions 
            |               |
            variables       methods

earlier the programing was written without oops 
1. difficult to manage the large level projects
2. code duplication
3. less security
4. difficult maintance

oops will solve above problems:
1. classes
2. objects
3. encapsulation (for security)
4. inheritance (code useablity)
5. abstraction  (hiding the implementation)
6. polymorphism   

#procedural programming
name = "ramya"
marks = 30
def display():
    print(name,marks)

display()

#OOP approach:
class Student:



 







'''
#OOP approach:
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        
def display(self):
    print(self.name,self.marks)
#object    
'''
s1 = Student("vijaya",98)
s1.display()
'''
# data + functions--->
'''
advantages:
1. code reusability
2. better organising of code--> modular & structure
3. security --> encapsulation 
4. easy maintance: update , debug
5. real world modelling
6. scalability : large applications
class:
class is an blue print of an object
collection of var,methods??
#blue print:
can be used to build many houses
how to define a class syntax:
class ClassName:
    pass
class: keyword creates class
classname: identifiers
pass : empty block

object:
instance of a class
            (or)
actual memory representation of a class

class Student:
    pass
#create an a object
obj = Student()#class name
print

obj--> instance name(object)
Student --> class name

'''
class Car:
    brand = "Audi"
    #method
    def start(self): # self refers to current object
        print("car started")
# create the object
# both objects has different memory locations
c1 = Car()
c2 = Car()
c1.start() # .(dot) operator to access / call the variables inside the class
c2.start()
c1.brand #class ---> object searches for brand inside the class

        
# create a class named as employee and create two variables company name and name_employee
# create two methods to access name and company_name

class Employee1:
    company_name = "chalapathi"
    def name(self):
        print("vijaya")
e1 = Employee1()
e1.name()
class Employee2:
     employee_name = "mehar"
     def company(self):
         print("chalapathi")
e2 = Employee2()
e2.company()

'''
constructor: _init_()
special method 
automatically called when object is created 

used: initializing the object data 
class Student:
    def_init_(self): #constructor
        print("constructor is called")
s1 = Student()

student()
|
object created
|
_init_ automatically called

if no constructor 
manually assign the value
if yes
automatic initialisation

class Student:
    pass
s1 = Student()
s1.name = "vijaya"
s1.branch = "AI"

'''
#example with constructor
class Student():
    def __init__(self):
        self.name = "vijaya"
        self.age = 20
        self.branch = "AI"
        
obj1 = Student()
print(obj1.name)
print(obj1.age)
print(obj1.branch)

'''
self --> current object(obj1)
self ---> obj1
'''
#constructor with parameters
'''
class Student:
    def_init_(self,name,age)
        self.name = name
        self.age = age
obj2 = Student("vijaya",28)
print(obj2.name)
print(obj2.age)


self --> obj2
name:"vijaya"
age : 20

obj2_______
name = "vijaya"
age = 20

step by step
1. object memory allocated
2.__init_ is called automatically
3. self points to the object
4. variables initialized
5. object returned 

default constructor 
class Test:
    def __init__(sef):
        print("default constructor")
t = test()
parametrized constructor
class Test:
    def__init__(self,x)
    self.x = 100
t = Test()

constructor                       |           Normal method
automatically called              |           manually call it
name fixed: __init__              |            any name
used for initialization           |            used for operations
executes during object creation   |            excetues when called 

class Student:
    def __init__(self):
        print("constructor")
    #normal method
    def display(self):
        print("normal method")

c1 = Student()
c1.display()
'''
class Student:
    def __init__(self):
        print("constructor")
    #normal method
    def display(self):
        print("normal method")

c1 = Student()
c1.display()
'''
Instance variables:
variables that belong to the object
separate copy created for every object

they store object specific data 

Student | Name     | Marks
s1        vijaya      98
s2         rajesh      99
each object stores its own data
'''
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        
s1 = Student("vijaya",99)
s2 = Student("rajesh",98)
print(s1.marks)
print(s2.marks)

'''
s1 object
----------
name = "vijaya"
marks = 98
s2 object
----------
name = "rajesh"
marks =93

objects don't share instance variables
'''
# instance methods
class Student:
    def __init__(self,name,marks):
        # instance variables
        self.name = name 
        self.marks = marks
# instance method 
    def display(self):
        print(self.name)
        print(self.marks)
s1 = Student("Rajesh",90)
s1.display()
'''
student.display(self)
|
self --> s1 
'''
'''
Dynamic object properties
adding the variables dynamically
ex:
class Student:
    pass
s1 = Student()
s1.name ="vijaya"
s1. age = 20
print()
'''

class Student:
    #class variable
    college_name = "city"
    def __init__(self,branch):
        #instance variable
        self.branch = branch

        #normal method 
    def display(self):
        print(self.college_name)
s1 = Student("ai")
s2 = Student("CSE") 
print(s1.college_name)     

'''
self: refers to current object 
        (or)
reference variable pointing to current object 
'''
class Student:
    def display(self):
        print("hello")
s1 = Student()
s1.display()
'''
s1.display()
|
student.display(s1)
|
self -s1(self points to s1)
'''
class Student:
    def show(self):
        print(self)
s2 = Student()
s1 = Student()
print(s2)
print(s1)
s2.show()
'''
    student class
    -------------
    college = city  # stored in class memory
    -------------
    |       |
    s1      s2
class employee:
    company = "google"
    def display(self):
        self.company = company
        print(self.company)
e = employee()
two ways access:
print(e.company)
#no object use
print(employee.company)
'''
'''
class methods:
accessing class variables we can use class methods
work with class variables
operate on class level data
@classmethod ---> decorator
'''
#ex: for class method
class Student:
    college = "CITY"
    @classmethod
    def show_college(cls):
        print(cls.college)
Student.show_college()
'''
@classmethod:
it is a decorator which tells python:
this method belongs to class not object
self ---> current object
cls ---> current class
'''
#Task : create a class named as employee 
# create one class variable
# use @classmethod to apply
# on method company_name
#print the company name
#using multiple objects
class Employee:
    company = "vijaya"
    @classmethod
    def show_company(cls):
        print(cls.company)
e1 = Employee()
e1.show_company()
e2 = Employee()
e2.show_company()
'''
difference between instance method and class method
instance method                  | class method
works on the object data         | works on class data 
uses self--> current object      | uses cls--> current class
needs object                     | directly using class 
acess the instance variables     | access class variables
# instance method: refers object 
def instance_method(self):
    print("Instance method")
#class method : referes class
@classmethod
def class_method(cls):
    print("class method")
'''
'''
Static method:
does not uses: object,class
They are:
utility/helper methods
not uses:
self,cls-->
ex: 
add()
multiply()

@staticmethod --> decorator
'''
#static method Example:
class calculator:
    @staticmethod #helper method
    def add(a,b):
        return a+b
print(calculator.add(10,20))
#independent method
#logically belongs to class but no data required from the class
class Message:
    @staticmethod
    def greet():
        print("hello Students")
print(Message.greet())

#Task: create a class named as student 
#create constructor
#class variables
#instance variable
#instance methods
#class method
#static method

class Student:
    company = "Infosis"
    #classvariable
    def __init__(self,name):
        #constructor
        self.name = name
        #instancevariable
    def display(self):
        #instancemethod
     print("branch",self.branch)
     @classmethod
     def show_company_name(cls):
         print("company_name",cls.company_name)
s1 = Student()
s1.display("vijaya","AI")
print()
        



    

        