loops 
     - execute repitative block of code 

print("welcome")
print("welcome")
print("welcome")
print("welcome")

for loop 

while loop 

range(start,end,step)

for i in range(5): # [0,1,2,3,4]
     print(i)

for i in range(1,3):
     print(i)

# execution flow [1,2]
i=1
    1 
i=2 
    2

for i in range(0,11,2):
     print(i)

#execution Flow 
[0,1,2,3,4,5,6,7,8,9,10]
i=0 
    0
i=2 
    2

print(list(range(0,10)))

a=["apple","orange","banana"]
for i in a:
     print(i)


print("a"*5)
print([1]*5)


for i in range(1,6):
     print("*"*i)


a=list(range(1,11))
print(a)



Syntax: 

initialization 
while condition:
     statement 
     incre/decre 


n=5 
i=0
while i<=n:
     print(i)
     i+=1

5-1 

i=5 
n=1
while(i>=n):
     print(i)
     i-=1



a="apple"
print(a[4])
print(a[-1])

Break # terminate from loop
continue  # skip the current iteration


for i in range(1,10):
     print(i)
     if i==5:
          break

for i in range(1,10):
     
     if i==5:
          continue
     print(i)



     # 1. reverse the string without using built in 
a="apple" 
rev=''
for i in a:
     print(i)
     rev=i+rev
print(rev)

a=123
rev=0
while a>0:
     r=a%10
     rev=rev*10+r 
     a//=10

print(rev)
#Execution Flow 
a=123 
     123>0 T 
          r=123%10 => 3 
          rev=(0*10)+3  =>3 
          a=a//10 => 123//10 =>12

a>0 (12>0) T 
          r=12%10 => 2 
          rev=(3*10)+2  =>32 
          a=a//10 =>  12//10 =>1 

a>0 (1>0)T 
          r=1%10 => 1 
          rev=(32*10)+1  => 321
          a=a//10 => 1//10 =>0 
0>0 F


loops 
1. [10,3,7,2,9] # sort ASC and DESC 
2. list(range(1,11)) # sum the even , product the odd
3. factorial 
4. anagram (listen and silent)



# nested Loop

outer => controls row 
inner => controls column and displaying Values 

# ***
# ***
# ***


for i in range(1,4): # [1,2,3]
     for j in range(1,4): # [1,2,3]
          print("*",end=" ")
     print()


# execution flow 

i=1 
     j=1   *
     j=2   *
     j=3   * 
i=2 
     j=1   *
     j=2   *
     j=3   * 
i=3
     j=1   *
     j=2   *
     j=3   * 



123
123
123

for i in range(1,4): # [1,2,3]
     for j in range(1,4): # [1,2,3]
          print(j,end=" ")
     print()


111
222
333

for i in range(1,4): # [1,2,3]
     for j in range(1,4): # [1,2,3]
          print(i,end=" ")
     print()


for i in range(1,4): #[1,2,3]
     for j in range(i):
          print("*",end="")
     print()

#execution flow 
i=1 
     j=0   #range(1)=>[0]  *

i=2 
     j=0     # range(2)=> [0,1] * *
     j=1   

i=3 
     j=0    # range(3)=> [0,1,2] * * *
     j=1 
     j=2



1
12
123

1
22
333


for i in range(1,4):
     for j in range():
          print(" ")
     for k in range():
          print("*")


  *
 **
***

