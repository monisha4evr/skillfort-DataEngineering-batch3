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


