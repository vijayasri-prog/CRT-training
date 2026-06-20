'''
What is Recursion?
Recursion is a programming technique where the function calls itself to solve smaller versions of same problem
ex
 function->calls itself --> again-->again
components:
1. Base case
A condition where the recursion stops
2. Recursive case
function calls it self with the smaller input
ex:
def hello(n):
    if n==0: # base condition
        return
    print(hello)
    # recursive case /call
    hello(n-1)

call stack : LIFO(last in first out)
it stores function calls in memory 

every function call:
gets added to stack 
removed after the completion

ex:
def fun1():
    print("fun1")
    func2()
    
def fun2():
    print("func2")
fun1()
main
fun1
func2
    
   0 |   count(0)|#pop    #base condition
   1 |   count(1)|#pop    After:1
   2 |   count(2)|#pop    After:2
   3 |   count(3)|#pop    After:3
   4 |   count(4)|#pop    After:4
   5 |   count(5)|#pop    After:5
   
   before:5
   before:4
   before:3
   before:2
   before:1
   
   After:1   #Returing phase
   After:2
   After:3
   After:4
   After:5
   
   code recursive call :
   ---> excutes while going down phase
   code after recursive call:
   --> excutes while returing
   
'''
'''
count(5) count(4)--->count(3)->count(2)-->count(1)-->count(0)


fact(5)=fact(n-1)*n
        = fact(4)*5
fact(4) = fact(3)
'''*fact(4)


def hello(n):
    if n ==0: # base condition
        return
    print("hello")
    # recursive case /call
    hello(n-1)
hello(5)
#added in stack and removed from stack if work is done
def count(n):
    if n ==0:
        return
    print("Before:",n)
    count(n-1)
    print("after:",n)
    '''
5! = 5 x 4 x 3 x 2 x 1
   = (n-1)!*(n-2).......n
   fact(n) = fact(n-1)*n
    '''
def factorial(n):
    if n ==0 or n== 1:
        return 1
    return n*factorial(n-1)
factorial(5) = factorial(4)*n
factorial(4) = factorial(3)
factorial(3) = factorial(2)
factorial(2) = factorial(1)
factorial(1) = 1
'''
call stack
|   |
|  fact(1) | pop 1x
|  fact(2) | pop 1*2
|  fact(3) | pop 1*2*3
|  fact(4) | 
|  fact(5) |



'''



    