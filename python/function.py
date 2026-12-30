# function 
 # => Reusable block of code , to perform some specific task

function definition 
function calling 

Syntax: 

def function_name(): # declaration
    pass 
    # statement 

function_name()  # calling


def greet():
    print("Welcome")

greet()


types :
1. built - in eg: (sum(),print(),min())
2. user - defined function 
3. lambda function 
4. recursion 
5. higher order 
6. Nested Function 

user - defined function 


# argument => Actual value - calling function 
# parameter => Alias value - definition part
# return => it return values to calling function
# argument count = parameter count

types 
------
1. without argument without return
2. without argument with return 
3. with argument without return 
4. with argument with return



1. without argument without return

def greet():
    print("Welcome")

greet()


2. without argument with return 

def add():
    a=10
    b=20
    c=a+b 
    return c

print(add())
print(add())
print(add())
print(add())
print(add())
print(add())

d=add()
print(d)


3. with argument without return 


def addittion(x,y): # parameter
    print("x value is: ",x) 
    print("y value is: ",y) 
    print(x+y)


# addittion(50,30)

a=10
b=30
addittion(a,b) # argument



# 4. with argument with return

def add(a,b):
    return a+b 

print(add(25,25))


def add(a,b,c):
    return a+b+c

print(add(25,25,5))


a=10
b=9

def display(a,b):
    print(a,b)

display() # TypeError: display() missing 2 required positional arguments: 'a' and 'b'


a=10
b=9
def display():
    print(a,b)

display()



def display():
    a=10
    b=9

display()
print(a,b) # NameError: name 'a' is not defined

def display():
    a=10
    b=9
    return a,b

a,b=display()
print(b)


def display():
    a=10
    b=9
    return a,b

a,b,c=display()
print(b) # ValueError: not enough values to unpack (expected 3, got 2)




def display():
    a=10
    b=9
    return a,b

a=display()
print(a)


a,b=[10,20]
print(b)

def display():
    a=10
    b=9
    return 

print(display())

# Types of argument
1. positional argument 
2. keyword argument 
3. default argument 
4. arbitary argument 

1. positional Arguments:

def display(name,city):
    print(f"Welcome {name}, from {city}") 


display("Ajay","Chennai")


2. keyword argument 

def display(a,b,c):
    print(a,b,c)

display(a=10,c=20,b=15)


def display(a,b,c):
    print(a,b,c)

display(10,c=20,a=15) # TypeError: display() got multiple values for argument 'a'


def display(a,b,c):
    print(a,b,c)

display(b=10,c=20,15) # Positional argument cannot appear after keyword arguments 


3. default argument 


def add(a,b,c):
    print(a+b+c)

add(10,20) # TypeError: add() missing 1 required positional argument: 'c'


def add(a,b=0,c=10):
    print(a+b+c)

add(10,20)

def mul(a,b,c=None):
    print(a*b*c)  # TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'

mul(1,2) 

def mul(a,b,c=None):

    if c is None:
        print("there is no value for non")
    else: 
        print(a*b*c)  # TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'

mul(1,2) 
mul(1,2,1)


4. arbitary argument  (packing=> store rest of the values into single variable)
    1. args(*) argument length  
    2. kwargs(**) keyword -length


a,b,c=[10,20,30] # unpacking
print(b) 

def display(a,*b):
    print(a,b)

display(1,2,3,4,5)

def display(a,b,c,*d):
    print(a,b,c,d)

display(1,2,3,4,5)


def display(a,**b):
    print(a,b)

display(a=1,b=2,c=3,d=4,e=5)


def display(a,b,/):
    print(a,b) # TypeError: display() got some positional-only arguments passed as keyword arguments: 'b'

display(5,b=10)


def display(*,a,b):
    print(a,b) # 

display(b=5,a=10)
display(5,b=10) # TypeError: display() takes 0 positional arguments but 1 positional argument (and 1 keyword-only argument) were given



def display(a,b,c,/,*,d,e):
    print(a,b,c,d,e)
print(type(display))

display(1,2,3,e=10,d=3)


def display(a,/,b):
    print(a,b)

display(1,b=2)


lambda 
    - Special Function 
    - anonymous 
    - n number of argument  
    - no need to mention return  
    - simple operation


Syntax: lambda argument:expression

sqr=lambda i :i*i
print(sqr(5))

find the given  number is even / odd 


evn_od=lambda i: " even" if i%2==0 else "odd"
print(evn_od(15))


sqr=10
print(type(sqr))


# recursion 
    - funciton call itself 


def fact(n):
    if n==1:
        return 1
    return n* fact(n-1)
print(fact(5))


Higher order function
    u can return / receive another function 


1. map
2. filter 
3. reduce

Syntax: map(function,iterable) 

a=[1,2,3,4,5]
print(list(map(lambda i:i*2,a)))
print(a)


def sqr(n):
    return n**2 
a=[1,2,3,4,5]
result=map(sqr,a)
print(list(result))


a=[1,2,3,4,5]
print(list(filter(lambda i:i%2==0,a)))
print(a)


nested function 
  function inside another function 


def outer():
    def inner():
        a=1
        print(a)
    inner()

outer()



def outer():
    print("welcome")
    def inner():
        a=10
        print(a)
    return inner

inn_function = outer()
inn_function()
print(type(inn_function))


def outer():
    x=10
    def inner():
        print(x)
    inner()

outer()


def outer():
    x=10
    def inner():
        nonlocal x
        x=5       
    inner()
    print(x)

outer()


1. iterator 
    - is an object  
    - allow us to access elements one by one from a collection 
    - it remembers current position and returns next element  whenever we request

2 method:
1. iter()  - returns iterators
2. next()  - return next element from iterator 


n=[1,2,3,40,20]
res = iter(n)
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))


2. Generator 
    - produces values one at the time instead of returning all values at once 
    - it automatically creates iterator and maintain its execution  

    - yield 

def sample():
    yield 10
    yield 20 
    yield 30

g=sample() 
print(next(g))
print(next(g))



3. Decorator
    - extend the functionality without modifing the original code 
    - denoted by @ symbol

def my_decorator(func):
    def wrapper():
        print("Before Execution")
        func() 
        print("After Execution")
    return wrapper 

@my_decorator
def greet():
    print("Hi Example for Decorator")

greet()


