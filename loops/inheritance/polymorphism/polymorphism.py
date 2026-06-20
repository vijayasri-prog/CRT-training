'''
What is polymorphism?
poly ---> Many
morphism --> forms
same methods /operators will behave different 

ex:
print(5+3)#8
print("Hello"+"world")#helloworld
            same operator
                |
            but diff behaviours
Types of polymorphism:
1. complie time
2. Run time polymorphism

#complie time--- method overloading
# no method overloading in python

Method overloading:
same method names
        +
different parameters

# *args --->variable length aruguments
python approach:
class Calculator:
      def add(self,a,b,c=0):
          print(a+b+c)
c1 = Calculator()
c1.add(10,20)
c1.add(10,20,30)
2.Run time polymorphism:
--->method overriding:
'''
'''
class Bird:
     def fly(self):
         print("Bird Flying")
class Eagle(Bird):
      def fly(self):
         print("Eagle is flying")
c1 = Eagle()
#method is  choosen during run time:
c1.fly()


'''
#DUCK TYPING in python:
#
# python focuses on behaviour not object type

'''
class Duck:
    def sound(self):
        print("Quack")
class Dog():
    def Bark(self):
        print("Dog will Bark")
def make_sound(obj):
    obj.sound()
d1 = Duck()
d2 = Dog()
make_sound(d1)
make_sound(d2)
'''
