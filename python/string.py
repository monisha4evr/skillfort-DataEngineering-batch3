# strings 
 - sequence of character 
- enclosed with '',"","""""" 


a='apple ' 

a="apple"

a="""apple
orange
banana
"""

print(a)


indexing

a="Practice makes a man Perfect"
print(a[16])
print(a)
print(a[8])
print(a[9])

#string[start:end:step]

a="0123456789"  # 456
print(a[::-1])

print(a[0:5:3])

print(a[2:5])
print(a[2:3])
print(a[7:10])
print(a[4:])
print(a[:4])
print(a[-4:-1])

print(a[6])
print(a[-4])

#slicing

a=[1,2,3,4]
a=123
print(a[2]) 

# String Methods 
    built in function 

Syntax: 

    string.method()


# 1. Case Conversion 

a="apple" 
print(a.upper())
print(a)

a="ORANGE"
print(a.lower())

a="python is easy to learn"
print(a.capitalize())
print(a.title())

a="Python is Easy To lEARN" 
print(a.swapcase())

2. Removing Space 
a =" Lazy brown fox "
print(a)
print(a.strip())
print(a.lstrip())
print(a.rstrip())

3. Search Method
1. find 
2. index 

a="Pineapple"

print(a.find('l')) # return index position 
print(a.find('p'))  
print(a.find('w'))
print(a.find('z'))
print(a.rfind('p'))
print(a.rfind('e'))

a="Pineapple"
print(a.index('l')) # return index position 
print(a.index('p'))  
#print(a.index('w'))
#print(a.index('z'))
print(a.index('p'))
print(a.rindex('e'))

# count 
a="Pineapple" 
print(a.count('p'))  # number of Occurance 

# startwith , endswith 

print(a.startswith('P'))
print(a.startswith('p'))
print(a.endswith('e'))
print(a.endswith('a'))

# replace  - old value with new value 

a="i like python"
a=a.replace('python','Java')
print(a)

a="i like python" 
print(a.split())
print(a)
a=a.split() # convert string to List
print('@'.join(a.split()) ) # convert string to List
print('@'.join(a.split()) ) # convert string to List

# join convert list to string
a=["apple","orange","banana"]
print(' '.join(a))
print(','.join(a))

a=1234
print(list(a)) # error

a="test.0001@gmail.com"
print(a.partition('@'))
print(a.partition('.'))
print(a.rpartition('.'))


sequence data types 
1. str 
2. list
3. tuple 
4. range


# validation 

a="12345a"
print(a.isnumeric())
print(a.isalpha())
print(a.isalnum())


a="apple"
print(len(a))
del a 
print(a)

a="apple"
print(a[10:4])
