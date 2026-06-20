'''








class Animal:
    def eat(self):
        print("animal is eating)
#child class
    class dog(animal):
    pass
# have to create object 
# for child class   
d1 = Dog()
d1.eat()


dog class does not contains eat()
                |
    python searches in animal class
                |
    method is found and executed
                
'''
#no inheritance
class Dog:
    def eat(self):
        print("eating")
class cat:
    def eat(self):
        print("eating")
#with inheritance
class Animal:
    def eat(self):
        print("eating")
class dog(Animal):
    pass
class cat(Animal):
    pass
c1 = cat()
c1.eat()

#accessing the parent variables
class person:
    def __init__(self):
        self.name = "glory"
class Student(person):
    pass
s1 = Student()
print(s1.name)
'''
Types of inheritance:
1. Single inheritance
2. multiple inheritance
3. multi-level inheritance
4. Hierachical inheritance
5. hybrid inheritance

1. single inheritance:
one child class inherits from one parent
            parent
               |
            child
example:
class Animal:
    def eat(self):
        print("eating")
class dog(Animal):
    def bark(self):
        print("barking")
d1 = dog()
d1.bark()
d1.eat()

2.multiple inheritance:
one child class inherits from multiple parents
                parent 1      parent2
                    \           /
                         child
#example:
class Father:
    def money(self):
        print("father's money")
class Mother:
    def gold(self):
        print("mother's gold")
class child(father,mother):
    pass
c1 = Child()
c1.gold()
c1.money()

3.multi-level inheritance:
inheritance chain of multiple levels
                grandparent
                    |
                 parent
                    |
                  child
#example 
class Grandparent:
    def house(self):
        print("Grand parents house")
class parent(Grandparent):
    def car(self):
        print("parents car")
class child(parent):
    def bike(self):
        print("child's bike")
c2 = child()
c1.house()
c1.car()
c1.bike()

4. Hierarichal inheritance:
multiple child classes inherit from single parent or one parent

                    parent
                    /     \
                  child1   child2
#example:
class Animal:
    def eat(self):
        print("Eating")
class dog(Animal):
    def bark(self):
        print("barking")
class Cat(Animal):
    def meow(self):
        print("meow)



5.hybrid inheritance
two or more inheritance types
hierarichal  and multiple

                    A
                   /  \\
                  B    C
                  \\   /
                     D
'''
'''
#example:
class A:
    def show_a(self):
        print("class A")
class B(A):
    def show_b(self):
        print("class B")
class C(A):
    def show_c(self):
        print("class C")
class D(B,C):
    def show_d(self):
        print("class D")
d1 = D()
d1.show_a()
d1.show_b()
d1.show_c()
d1.show_d()
'''
'''
#check the inheritance
Class Animal:
    pass
class Dog(Animal):
    pass
c1 = Dog()
print(isinstance(c1,dog))
print(issubclass(dog,Animal))

clas parent:
    def __init__(self):
        print("constructor called")
class child(parent):
    pass
c1 = child()

1.methods
2. variables
3. constructor

'''
# problem 1:
#create a parent class animal with method sound() that should print animal makes sound
class Animal:
    def sound(self):
        print("animal makes sound")
class Dog(Animal):
    pass
c2 = Dog()
c2.sound()

#problem 2
# create a parent class college 
#class variable -->college name
# create a child class student with:
#instance var--> student_name
'''
class College:
    college_name = "city"
class Student():
    def __init__(self,Student_name):
        self.Student_name = Student_name
    def display(self):
        print(self.college_name)
        print(self.Student_name)
c1 = Student("vijaya")
c1.display()
'''   
#problem 3:
#create vehicle class with method start()
# car class inheriting vehicle 
# sportscar class inheriting the car
#add method:
#speed()
#inside the sports car:
#call:
#start()
#speed()using sports car
class Vehicle:
    def start(self):
        pass
class Car(Vehicle):
        pass
class Sports_car(Car):
    def speed(self):
        print("speed")
obj = Sports_car()
obj.start()
obj.speed()

#problem 4:
#employee skill system
#create:
# class programming with method coding()
# class designer with method designing()
# create a child class employee inheriting both classes
#call both methods using employee objects
class Programming:
    def coding(self):
        pass
class Designer:
    def desiging(self):
        pass
class Employee(Programming,Designer):
    print("employee is a coding")
e3 = Employee()
e3.desiging()
e3.coding()
'''
Employee Bonus Mgmt
A company wants to calc
yearly bonuses for 
different types of employees 
create a base class Employee:
with:
name , salary 
create method:
calculate bonus()

then create two child classes 
developer
Bonus = 20% of salary 
manager 
Bonus = 35% of salary 
write a program to:
1.Take employee details as input
2.create objects based on employee type
3.Display:
employee name 
role
Bonus amount 

input format:
role,name,salary

output format:
Name:<name>
Role:<role>
Bonus:<bonus>

Sample:
3
Developer Rahu1 50000
Manager   Sneha 80000
Developer Arjun 60000

output:
Name:Rahul
Role:Developer
Bonus:10000.00
    
'''
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def calculate_bonus(self):
        return 0
class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.20
class Manager(Employee):
    def calculate_bonus(self):
        return self.salary *0.35
n = int(input())
employees = []
for _ in range(n):
    role,name,salary = input().split()
    salary = int(salary)
    if role == "Developer":
        emp = Developer(name,salary)
    elif role == "Manager":
        emp = Manager(name,salary)
employees.append((role,emp))

for role,emp in employees:
    print(f"Name:{emp.name}")
    print(f"Role:{role}")
    print(f"Bonus:{emp.calculate_bonus}")
    print()
    
'''
  Online course Access System
An online learning platform provides 
different levels of course access
create a parent class Course: with
-> Student_name 
create a method:
access_level():
Then create two child classes 
->FreeCourse
Access Level = "Limited Access"
->Premium Course 
Acess Level = "Full ACcess"
write a program:
1.Accept student details 
2.Create objects using inheritance 
3.Print Student access information

input:course_type,student_name

sample:
4
Free Amit
Premium Neha
Free Rohan
Premium Rakesh

output:
Student:Amit
Course_type:Free
Access:Limited Access  
    
'''
    
class Course:
    def __init__(self,Student_name):
        self.Student_name = Student_name
    def access_level(self):
        return  "no Access"
class FreeCourse(Course):
    def access_level(self):
        return "Limited access"
class Premium(Course):
    def access_level(self):
        return "Full access"
n = int(input())
student = []
for _ in range(n):
    Course_type,name = input().split()
    if Course_type == "Free":
        student = FreeCourse(name)
    elif Course_type == "Premium":
        student = "premium course"
    student.append((Course_type,name))
for Course_type,student in student:
    print(f"Student:{student.Student_name}")
    print(f"Course_type:{Course_type}")
    print(f"Course_type:{Course_type}")
    print(f"Acess:{student.access_level}")
    print()

    
    
    
    
    
        

    