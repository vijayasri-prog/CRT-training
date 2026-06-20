'''
programming needs some symbols to do operations

symbols  --->operators
operators:performs the operations between the operands



1.arthematic operations
addition-->+
substraction-->-
division--->/
always returns the float values
floor division--->//
example:
print(10//3)
output:3
modular--->%
returns --->remainder
example:
print(10%3)
output:1
power-->*
example:2**3-->8




#assignment operators
Equal -->assigns a value
total=total+1
total =+1


#comparison &relational operators

~comparison operators
to compare values and return boolean value
greater>
smaller<
Equality==,
Example:
s=10
if s==10:

~ logical operators
to check multiple conditions

1.and-->&(when both the conditions are true)
2.or -->|`(any one is true)
3.not-->!(opposite results)

#bitwise operators:


it performs operations bit by bit
computer understands 0's and 1'smaller
it compares each and every bit



operator    | name
&             Bitwise And
|             Bitwise or
^             Bitwise XOR
~             Bitwise not
<<            Left shift
>>            Right shift

'''
x=10
x=x+1
print(x)

x=x-1
x-=1
print(x)

y=0
y=y+5
y+=5
print(y)

S=10
if S==10:
    pass
print(S==10)
print(S>20)
      
#logical operators:
age=2
has_id=True
print(age>=20 and has_id)

#logical or
print(True or False)

#Not operators

print(not True)

#write a program using logical operators
#1.should have id card
#2.hall ticket
#print enter the exam hall
has_id_card=True
has_hall_ticket=True
if has_id_card and has_hall_ticket:
    print("enter the exam hall")