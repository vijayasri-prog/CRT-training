'''
Exception Handling:
Error: an error is a problem in the program causing abnormal termination
1. syntax error
2. Runtime errors --> exceptions
---> occurs while exceuting the program 
Ex: 
a = 10
b = 0
c = a/b ---> zero division error
3. logical errors
program runs but gives wrong output
example: 
print(2*3+5)

What is Exception handling?
Exception handling is a mechanism to handle  runtime errors gracefully without 
stopping the program 

without exception :
1. program crashes
2. poor user experience
3. data loss possible

with exception:
1. program will exceute normally
2. proper error message
3. safer application

#basic exception handling:
syntax:
keywords:try,catch,finally,raise

try:
    risky code
except:
    handling code 
'''
# lets write our firt program
try:
    num = int(input("Enter a number:"))
    print(10/num)
except:
    print("some error occurd")
#risky code will be inside try 
# if exception occurs -> except executes

#above is not a good practice
#hides actual problem
# difficult to debug
try:
    num = int(input("Enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("cannot divide with 0")
except ValueError:
    print("Input should not be a string")
'''
common python exceptions:
1. ZeroDivisionError ---> divide with zero
2. ValueError ---> Invalid input
3. TypeError ---> wrong datatype
4. IndexErroe ---> Invalid error
5. KeyError ----> Invalid dictionary key
6. FileNotError ---> File missing
7. AttributeError ---> Invalid Attribute
8. NameError ---> variable is not defined
'''
#Example:
try:
    lst = [10,20,30]
    index = int(input("Enter the index:"))
    print(lst[index])
except IndexError:
    print("index out of range")
    
except ValueError:
    print("please enter integer")
#Else: if no exception occur 
''''
try:
    code
except:
    handling
else:
    succcess block 

'''
try:
    lst = [10,20,30]
    index = int(input("Enter the index:"))
    print(lst[index])
except IndexError:
    print("index out of range")
    
except ValueError:
    print("please enter integer")
else:
    print("no exception error")    
#another example:
try:
    num = int(input("Enter number"))
    result = 100/num
except ZeroDivisionError:
    print("zero")
else:
    print(result)
'''
#finally
finally block executes always
used for:
1. closing files
2. closing database connections
3. cleanup activities
try:
    code
except:
    handling
finally:
    cleanup code
'''
try:
    file = open("data.txt")
except FileNotFoundError:
    print("file not found")
finally:
    print("execute completed")

# example ATM Machine:
try:
    print("transaction is processing")
except:
    print("Transaction failed")
finally:
    print("thanks for using ATM")
    
try:
    a = 10/0
except ZeroDivisionError as e:
    print("error:",e)
#nested try blocks
try:
    print("outer try")
    try:
        num = int(input("Enter number"))
        print(10/num)
    except ZeroDivisionError as e:
        print("error:",e)
except:
    print("outer Exception")
#raise : used to manually 
# generate exceptions

age = int(input("Enter the age"))
if age<18:
    raise ValueError("Age should be 18 or greater")
print("Eligible")
    
#why custom exceptions:
class MyException(Exception):
    pass
# bank application:
class InsufficientBalance(Exception):
    pass
balance = 5000
Withdraw = int(input("Enter the amount"))
if Withdraw > balance:
    raise InsufficientBalance("not enough balance")
print("Withdraw successful")

#task: write a custom exception 
'''
class Canteen(Exception):
    pass
class InsufficientBalance(Exception):
    pass
balance = 100
transaction = int(input("Enter the transaction"))
if transaction < balance:
    raise InsufficientBalance("not enough balance")
print("transaction successfull")
'''
#student result
'''
class Student:
    def __init__(self,marks):
        self.marks = marks
    def calculate_result(self):
        try:
            average = sum(self.marks)/len(self.marks)
            print(average)
        except ZeroDivisionError as e:
            print("error:",e)
t([])
e.result()
'''
# 
def login(self,username,password):
    try:
        if username !="admin":
            raise ValueError("Invalid username")
        if password !="admin123":
            raise ValueError("Invalid password")
        print("login successful")
    except ValueError as e:
        print("error:",e)

#Generic Exceptions:
try :
    print(10/0)
except Exception as e:
    print(e)
'''
Accept account balance and withdrawl amount 
raise Exceptions if:
1. withdrawl amount is -ve
2. withdrawl amount exceeds balance
3. withdrawl amount exceeds daily limit of 25000
4. display remaining balance if transaction successful
'''
class InvalidMarksError(Exception):
    pass
class Student:
    def __init__(self):
        self.marks = []
    def input_marks(self):
        try:
            for i in range(5):
                mark = int(input(f"Enter subject marks"))
            if mark < 0 or mark > 100:
                raise InvalidMarksError("Marks sholud be positive number")
            self.marks.append(mark)
            average = sum(self.marks)/5
            print("Average:",average)
            if average >= 75:
                print("Distinction")
            elif average >= 65:
                print("First class")
            elif average >=40:
                print("pass")
            else:
                print("fail")
        except ValueError:
            print("only numericals are allowed")
        except InvalidMarksError as e:
            print(e)
obj = Student()
obj.input_marks()
'''
An ecommerce company validates order processing
the system should accept:
1. product stock
2. payment status
3. delivery address
raise exception if :
1. stock unavailable
2. payment failed
3. address is empty
if all validation pass:
print("order successfuly placed")
'''
class OutofStockError(Exception):
    pass
class PaymentFailedError(Exception):
    pass
class InvalidAdressError(Exception):
    pass
class Order(Exception):
    def __init__(self,stock,payment_status,address):
        self.stock = stock
        self.payment_status = payment_status
        self.address = address
    def place_order(self):
        try:
            if self.stock <=0:
                raise OutofStockError("product unavaliable")
            elif self.payment_status :
                raise PaymentFailedError("payment is failed")
            elif self.address.strip() =="":
                raise InvalidAdressError("invalid address")
            print("order placed successfully")
        except OutofStockError as e:
            print(e)
        except PaymentFailedError as e:
            print(e)
        except InvalidAdressError as e:
            print(e)
stock = int(input("Enter the stock"))
payment = input("payment successful(Yes/No)")
payment_status = payment == "yes"
address = input("enter address")
obj = Order(stock,payment_status,address)
obj.place_order()

'''
The program should accept:
1. accept filename from user
handle:
1. file not found
2. permission denied
3. empty file
display:
number of lines 
number of words
number of characters
'''
#task:3
'''
1.accept filename from user
handle:
1.file not found
2.permission denied
3.empty file
Display:
number of lines :len(file,)
number of words
'''
class EmptyFileError:
    pass
class FileAnalyzer:
    def analyze(self,filename):
        try:
            file = open(filename)
            content = file.read()

            if content.strip() == "":
                raise EmptyFileError("file is empty")
            lines = len(content.splitlines())
            words = len(content.split())
            characters = len(content)
            #display the outputs
            print("Lines :",lines)
            print("words:",words)
            print("charecters:",characters)
            file.close()
        except PermissionError as e:
            print(e)
        except EmptyFileError as e:
            print(e)
        finally:
            print("analysis completed")
filename = input("enter the filename")
obj = FileAnalyzer()
obj.analyze(filename)
