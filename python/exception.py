Exception Handling 
 # Error Types 
 # 1. Compile time error  (syntax)
 # 2. runtime time error  


a=10 
b=0

print(a/b)


1. try : expect errors in future
2. except : catch the error
3. else : there is no error then Else block will execute
4. finally : it runs everytime
5. raise : custom error


#exception 
1. generic Exception (handle all Errors)
2. Specific Exception (ValueError,TypeError,ZeroDivisionError)


a="10"
b=20
print(a+b)

a="10"
try:
    print(int(a))
except ValueError:
    print("only valid string can convert into integer")


a="Apple"
try:
    print(int(a))
except ValueError:
    print("only valid string can convert into integer")
except TypeError:
    print("Type Error")


a="Apple"
try:
    print(int(a))
except ValueError,TypeError:
    print("Error Occured")


a=10
b=0
try:
    print(a/b)
except Exception as e:
    print(e)

    

a="Apple"
try:
    print(int(a))
except Exception as e:
    print(e)
except ValueError,TypeError:
    print("Error Occured")


a="Apple"
try:
    print(int(a))
except ValueError,TypeError:
    print("Error Occured")
except Exception as e:
    print(e)


# else

a=10
b=10
try:
    print(a/b)
except Exception as e:
    print(e)
else :
    print("no Error")

# finally

a=10
b=0
try:
    print(a/b)
except Exception as e:
    print(e)
else :
    print("no Error")
finally:
    print("I  Runn all the time")


# raise => custom Error

age_limit >18
2 ways 

1. way 


def checkage(age):
    if age<18:
        raise ValueError("Below 18")
    else:
        print("you are eligible")


try:
    checkage(11)
except Exception as a:
    print(a)

2. Way 

class AgeLimit(Exception):
    pass 

def checkage(age):
    if age>18:
        raise AgeLimit("Above 18")
    else:
        print("you are eligible")


try:
    checkage(19)
except Exception as a:
    print(a)




