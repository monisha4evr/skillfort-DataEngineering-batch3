collection 
1. list 
2. tuple 
3. set 
4. dict 

list 
1. denoted by [] 
2. Hetrogenous 
3. mutable 
4. allow Duplicates 
5. Ordered


tuple 
1. denoted () 
2. Hetrogenous 
3. Immutable 
4. allow Duplicate 
5. ordered 


set 
1. denoted {}
2. Hetrogenous 
3. Mutable 
4. not allow Duplicate 
5. un ordered 


dict 
1. denoted {k:v}
2. Hetrogenous 
3. Mutable 
4. keys are unique (immutable) , values may duplicate
5. ordered 


#list 

a=[1,2,3,4,5]
print(a)
print(type(a))

3 ways 

1. append (add value at the end of the list)
2. extend (add value at the end of the list)
3. insert (u can add at any index position)

a=[1,2,3,4,5]
a.append(6)
print(a)
a.append([7,8])
print(a)
#a.append(6,7) # wrong
print(a) 

a=[1,2,3,4]
print(len(a))
#a.extend(9)
a.extend([5,6])
print(a)

a.insert(2,8)
print(a)

# remove 



1. pop() 
2. remove()

a=[1,2,3,4]
a.remove(2)
print(a)

a=[1,2,2,2,3,3,4,5,6]
a.remove(2)
print(a)

print(a.pop())
print(a)

a=[1,2,3,4]
a.pop()
print(a)
a.pop(1)
print(a)

a.clear()
print(a)

del a
print(a)

a=[1,2,2,2,3,4,2,5,2,2,6,2]
print(a.count(2))

a=[1,2,3,4] 
b=a.copy() #
print(b)

b.append(5)
print(a)
print(b)
print(id(a))
print(id(b))

a=[1,2,3,4] 
c=a
print(c)
c.append(5)
print(c)
print(c)
print(id(a))
print(id(c)) 

a=[1,2,6,3,9,4]
print(sorted(a))
print(a)


a=[90,20,50,30,10]
a.sort()
print(a)


a.sort(reverse=True)
print(a)


a=[90,20,50,30,10]
a.reverse()
print(a)


tuple 

a=(1,2,3,4)
print(a.count(1))
print(a.index(10))

a=(1) 
print(type(a)) # int

a=(1,)
print(type(a))

set 
a={1,1,2,3,4}
print(a)
a.add(8)
print(a)

a={1,2,3}
b={3,4,5} 

print(a.symmetric_difference(b))
print(a^b)

print(a.difference(b))
print(a-b)


print(a.union(b))
print(a|b)

print(a.intersection(b))
print(a&b)

b={}
print(type(b))

a=set() 
print(type(a))

fruits={
    "name":"apple",
    "color":"red"
}

print(fruits.values())
print(fruits.items())
print(fruits)
print(fruits['name'])
print(fruits.get('name'))
print(fruits.keys())
print(fruits['color'])
fruits['color']='Green'
print(fruits)
fruits['qty']=50
print(fruits)
print()
