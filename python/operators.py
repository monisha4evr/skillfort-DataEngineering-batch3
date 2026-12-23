operator 

1. Arithmetic Operators  (+,-,*,/,%,//,**)
2. Bitwise operator 
3. assignment operator  (+=,-=,*=,/=)
4. comparision operator (==,!=,>=,<=,>,<)
5. logical operator (and , or, not)
6. membership operator 
7. identity operator


a=10 
b=20 
print(f"addition of a and b {a+b}")
print(f"sub of a and b {a-b}")
print(5*2)
print(5/2)
print(5//2)
print(5%2) 
print(5**2)

2.assignment operator 

a=10
a,b=20,30 
print(b) 

a=10 
a+=5
print(a)
a-=2 
print(a)

a=50
b=50

print(a==b)
print(a!=b)
print(a>=b)


and 

T T => T 
T F => F 
F T => F 
F F => F 

or 
T T => T 
T F => T 
F T => T 
F F => F 

and 

T => F 
F => T 


a=10 
b=20 

print(a==b and a<=b ) 
print(a<b and a<=b)

print(10 and 0)

print(10 and 20)

print(0 and 1)


a=10 
b=15
c=5
print(a<b or a<c)

print(15 or 0)
print(0 or 50)

a=18
print(not a==18)


a=12
b=10
print(not a<b) 

a=15 
print(not a>5)

print(not 0)

a=" "
print(bool(a))

a="False"
print(bool(a))

a=False
print(bool(a))

a=[]
print(bool(a))

# task1 => make a list - truty and falsy 

# 5. Identity Operator 
- checks variables refer same object in memory 
- is  (Same Object)
- is not (different Object)


a=10 
b=10 
print(a is b)
print(a is not b)

a=10
b=20 
print(a is b)
print(a is not b)

a=[1,2,3]
b=[1,2,3]
print(a is b)
print(a is not b)

a=[1,2,3]
b=a
b.append(5)
print(a)
print(a is b)
print(a is not b)

a=[1,2,3]
b=a.copy()
print(a is b)
print(a is not b)


a=(100,2,3000)
b=(100,2,3000)
print(a is b)

a=10 
print(a is None) 

# Membership Operator 
- check whether a Value present inside the collection or not?
- in 
- not in 

n=[10,20,30,40,50]
print(30 in n)
print(100 in n)
print(100 not in n)

name="python programming"
print("Python" in name)
print("Python" not in name)


student={
    "name":"Ashok",
    "course":"Data Engineering",
    "City":"Marathahalli"
}
print("name" in student)
print("Ashok" in student) 

# 7. Bitwise Operator

- Binary based operation 

&  and 
| or
~ not
^ xor
<< left shift 
>> right shift


a=6
b=2 

print(~a)

print(a & b)
print(a | b)
print(a^b)



print(bin(a))
print(bin(b))

5=101
2=010   
-----
  111

a=5
print(a<<2)
print(a>>2)