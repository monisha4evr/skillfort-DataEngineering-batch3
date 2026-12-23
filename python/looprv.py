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







