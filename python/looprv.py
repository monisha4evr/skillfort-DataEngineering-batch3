print("welcome")
print("welcome")
print("welcome")
print("welcome")
print("welcome")

print('1')
print('2')
print('3')
print('4')
print('5')
print('6')


1. for  eg: to read collection
2. while 


for i in collection:
    stemtn


Syntax: range(start,end,step)

a=list(range(1,10))
print(a)

a=list(range(0,11,2))
print(a)
a=list(range(1,10,2))
print(a)

for i in range(1,6): # [1,2,3,4,5]
    print(i)

for i in range(5,0,-1): # [1,2,3,4,5]
    print(i)


a=["a",'b','c','d']
for i in a:
    print(i)

a=[2,3,5,7,6,8,9]
for i in a:
    if i %2==0:
        print(i)
    else:
        print('odd')

a="apple"
rev=''
for i in a:
    rev=i+rev
print(rev)

# execution flow 

# i=a
#     rev=a+'' => a 
# i=p 
#     rev=p+a => pa 
# i=p 
#     rev=p+pa => ppa 
# i=l 
#     rev=l+ppa => lppa 
# i=e 
#     rev=e+lppa => elppa
 

break => break the loop 
continue => skip the current iteration
#pass => to ignore identation error

for i in range(5):
    pass
print("end of Loop")


for i in range(1,11):
    print(i)
    if i==5:
        break

for i in range(1,11):    
    if i==5:
        continue
    print(i)


a=123
while condi:
    incre/decre 


a=123
print(123//10)
print(123%10)

a=123
rev=0
while a>0:
    r=a%10
    rev=rev*10+r
    a//=10
print(rev)

execution
a=123 
rev=0
123>0 T 
    r=3
    rev=3
    a=12
a=12 
12>0 True 
    r=2 
    rev=30+2 => 32 
    a=1
a=1 
1>0 True 
    r=1 
    rev 320+1 321
    a=0 


for i in range(1,4):
    for j in range(1,4):
        print("*",end=' ')
    print()

123
123
123

for i in range(1,4):
    for j in range(1,4):
        print(j,end=' ')
    print()

# execution flow  [1,2,3]
i =1 
    j [1,2,3]  1 2 3
    j=1
    j=2
    j=3
i=2     
    j=1 1 2 3
    j=2 
    j=3 


for i in range(1,4):
    for j in range(1,4):
        print(i,end=' ')
    print()


for i in range(1,4):
    for j in range(i):
        print("*",end='')
    print()

list comprehension 

print([i for i in range(10)])
print([i for i in range(10) if i%2==0])

for i,v in enumerate(range(1,10)):
    print(i,v)


Exception handling 
1. Generic Exception 
2. Specific Exception


try  -> 
except -> handle exception
else -> when no error 
finally -> run everytime 
raise -> custom error 

try:
    #print(5/0)
    print("5"+10)
except ZeroDivisionError,TypeError:
    print("Error occured")

try:
    #print(5/0)
    print("5"+10)
except ZeroDivisionError:
    print("Error occured")
except TypeError:
    print("cannot add with str")
    print("Error occured")

try:
    #print(5/0)
    print("5"+10)
except ZeroDivisionError:
    print("Error occured")
except TypeError:
    print("cannot add with str")

try :
    print(5/0)
except ZeroDivisionError:
    print("cannot divide ")
else:
    print("no eeeror")
finally:
    print("i run ervery time")

def checkage(a):
    if a<18:
        raise ValueError("Age must be above 18")


try :
   checkage(12)
except TypeError:
    print("Error")
else:
    print("no eeeror")
finally:
    print("i run ervery time")


class AgeLimit (Exception):
    pass 

def checkage(a):
    if a<18:
        raise AgeLimit("Age must be above 18")


try :
   checkage(12)
except AgeLimit as e:
    print(e)
else:
    print("no eeeror")
finally:
    print("i run ervery time")


a=[1,2,3,4,3,3,3,4,4,2,1,4]
b={}
for i in a:
    if i in b:
        b[i]+=1
    else:
        b[i]=1
print(b)

# find largest
a=[5,2,8,3,0]
temp=a[0]
for i in a:
    if i>temp:
        temp=i 
print(a)

# sort 

a=[4,1,8,2,9]
for i in range(len(a)):
    for j in range(len(a)-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a)

from collections import Counter

numbers = [10, 20, 10, 30, 20, 10, 40, 30, 50]
result = Counter(numbers)
print(result)



Function:
--------

- reusable block of code . to perform some specific Task  


types : 
1. build in (method)
2. user defined 
3. recursion 
4. lambda 

syntax: 
1. function calling 
2. function definition /declaration


def function_name():
    statement 

function_name() 

# argument  => actual value (calling)
# parameter => alias name (definition)
# return => keyword it returns the value to calling 
# NOTE: argument and parameter counts need to be same

def greet():
    print("Welcome to Python Programming")

greet()


types:
1. without argument without return 
2. without argument with return 
3. with argument without return 
4. with argument with return

2. without argument with return 

def add():
    a=10
    b=20
    c=a+b
    return  c

a=add()
print(a)

print(add())


3. with argument without return 

def add(x,y):
    print(x+y)

add(2,4)


4. with argument with return

def add(x,y):
    return(x+y)

print(add(2,4))

a=10
b=20
def add(a,b):
    print(a+b)
add(a,b)

a=10
b=20
def add():
    print(a+b)
add()


def add():
    a=10
    b=20
    print(a+b)
add()

print(a,b)



def add(x,y,c):
    return(x+y)  

print(add(2,4)) # TypeError: add() missing 1 required positional argument: 'c' 


# types of Arguments 
1. positional Arguments
2. keyword argument 
3. arbitary argument 
4. default argument 


1. positional Arguments
def mul(a,b):
    print(a*b)

mul(5,2)


2. keyword argument 

def display(a,b):
    print(a,b)

display(b=5,a=2)

def display(a,b,c):
    print(a,b,c)

display(9,c=5,b=2)

3. default argument

def display(a,b,c=0,d=None):
    print(a,b,c,d)

display(1,2)
display(1,2,3)
display(1,2,3,4)
display(1,2,3,4,5)


4. arbitary argument 
1. positional length  (*)
2. keyword length (**)

a,b=[10,20]
print(a,b)

def display(a,*b):
    print(a,b)

display(1,2,3,4,5)
print(type(display))


def display(a,**b):
    print(a,b)

display(a=1,b=2,c=3,d=4,e=5)


def display(a,b,c,/):
    print(a,b,c)

display(1,2,c=3) # TypeError: display() got some positional-only arguments passed as keyword arguments: 'c'


def display(*,a,b,c):
    print(a,b,c)

display(1,b=2,c=3) # TypeError: display() takes 0 positional arguments but 1 positional argument (and 2 keyword-only arguments) were given



# lambda
- single line expression 
- cannot do complex task 
- anonymous 

a=5 
def fun(a):
    print("Even" if a%2==0 else "odd")
fun(a)


Syntax: lambda argument:expression 


var=lambda a: "Even" if a%2==0 else "odd"
print(type(var))
print(var(10))


var=10
print(type(var))


def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
print(fact(5))


# 5*fact(4)
# 5*4*fact(3)
# 5*4*3*fact(2)
# 5*4*3*2*1=>120

