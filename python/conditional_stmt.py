Conditional Statement 

it executes statement based on Condition 

if 
if else 
elif 
nested if 
Ternary operator  


# Simple if 
Syntax : 

if condition : 
    statement 


age=1
print("Simple If")
if age>=18:   # 1>=18 
    print("age is above 18")
print("End of Program")

if 1:
    print("i am inside if")
print("Python Programming")

if 0:
    print("i am inside if")
print("Python Programming")

if "":
    print("Inside if")


if 1:
    pass
print("Stament")


if else 

syntax 
if condition :
    true block 
else :
    false block 

age=1
if age>=18: 
    print("age is above 18")
else :
    print("Age is Belove 18")


age=18
voter_id=False 

if age>=18 and voter_id:
    print("you are Eligible to Vaote")
else:
    print("Not Eligible")


# elif 
if cond1:
    statement1 
elif cond2 :
    statement 2
else:
    elsestatement 


a=10
b=30
c=15

if a>b and a>c:
    print("A is Bigger")
elif b>c:
    print("B is Bigger")
else:
    print("c is Bigger") 

# Nested if 
    - if inside if  


Syntax:
if condi1:
    if condi2:
        pass 
    else :
        pass 
else:
    pass


age=18
voter_id=True
if age>=18:
    if voter_id:
        print("Eligible")
    else:
        print("Need Voter id")
else:
    print("not Eligible")

# Ternary Operator
- simplest form of if else 

Syntax: 

"value_if_true" if condition else "Value if False"

# find the even number is even or odd
a=17
if a%2==0:
    print("Even")
else:
    print("odd")

a=18
print("Even" if a%2==0 else "Odd")

a="madam"
b=a[::-1]
print(a,b)

if a==b:
    print("palindrome")
else:
    print("not a palindrome")

#match 

a=11

match a:
    case 0:
        print("sunday")
    case 1:
        print("monday")
    case 2:
        print("Tuesday")
    case _:
        print("Not matching")


a=1 

match a:
    case 0|1|2|3|4|5:
        print("Weekday")
    case 6|7:
        print("weekend")
    case _:
        print("not a valid Number")


