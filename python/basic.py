a=10 
print(type(a))

a="apple"
print(type(a))
print(id(a))

a=10.5
print(type(a))
print(id(a))


a=10
b=10 

print(id(a))
print(id(b))


a=10.5
print(id(a))
a=12
print(id(a))


a="apple"
b="apple"

print(id(a),id(b)) 



a=b=c=0

print(b)

a,b=10,20
print(b)



# data type

# ordered , unordered
# mutable (changable) immutable (cann't change)
# duplicate 
# hetrogenous and homogenous


immutable 
------
int (numeric -integer ) 0-9 (+,v)  +9, -9 
float (decimal) +,- 
bool boolean  True / False 
str " ",'' ,""""""
None Type , Empty / null  



mutable 
List 

a=[10,10.5,"apple"]
print(type(a))

# tuple (Immutable)
a=(10,10.5,"apple")
print(type(a))

set - {10,10.5,"apple"} - > mutable,

a={1,1,2,3,4,4,4,4}
print(a)
print(type(a))

dict dictionary  # mutable
a={
    "name":"apple",
    "color":"red"
}

print(a)
print(type(a))

a="apple"
print(a[3])



mutable 
1.list 
2. set 
3. dict 

immutable 
1. tuple 
2. int 
3. float 
4. str 

# type casting

converting one data type to another 

1. explicit (manual)
2. immplicit (automatic)


a=10 
b=12.5 
c=a+b
print(type(a))
print(type(b))
print(type(c))


a=10
b=2
c=a/b
print(type(a))
print(type(b))
print(type(c))


explicit

int()
float()

a=10
print(type(a))
a=str(a)
print(type(a))
a=float(a)
print(type(a))

a="apple"
print(int(a))

a="120"
print(type(a))
print(type(int(a)))

a="+10"
print(type(int(a)))


a="*10"
print(type(int(a)))


a="10.5"
print(type(int(a)))









