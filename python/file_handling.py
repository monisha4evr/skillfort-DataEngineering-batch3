# File Handling is the process of Creating , reading ,writing / modifing files  

why we need to ?
1. to store data permanently 
2. to retrived Stored information 
3. modify the content 
4. to share data with others  

Types of files in Python 

1. text files 
2. binary file  

Syntax: 

file = open("file_name","mode")
file.close()

mode 
r => read 
w => write  ( it overwrites the data in exisiting file )
a => append (add content to exsisting file)
x => create a new file
w+ => write and read ;overite 
r+ => read and then write 
a+ => append and read  


rb => read binary 
wb => write binary 
ab => append binary 


file=open("siva.txt","w")
file.write("python is easy to learn")
file.close()

file =open("siva.txt","w")
file.write("Example for Write Method")
file.close()

fruits=["apple\n","orange\n","Banana\n","Grapes"]
file =open("siva.txt","w")
file.writelines(fruits)
file.close()


file =open("siva.txt","a")
file.write("\n Guava")
file.close()


# read data from files 
1. read()  -> it read all the record 
2. readline() -> it read one line at the time (from cursor to till the end)
3. readlines() -> it also read whole file and convert into list


f=open("siva.txt","r")
print(f.read())
f.close()


f=open("siva.txt","r")
print(f.readline())
f.close()

f=open("siva.txt","r")
print(f.readlines())
f.close()

# with 
     - it automatically closed after the execution

with open("filename","mode") as alias_name:
     alias_name.write()


with open("aravind.txt",'w') as file:
     file.write("Where there is a will there is a way")


file pointer method 

tell() -> returns the current position of the pointer
seek() ->  moves file pointer to specific position 

with open("aravind.txt","r") as f:
    print(f.tell())
    print(f.read(5))
    print(f.tell())
    f.seek(0)
    print(f.tell())


f=open("neswan.txt",'x')


with open("sunset.jpg",'rb') as f:
    data= f.read()

print(type(data))

with open("aravinda.jpg","wb") as fi:
     fi.write(data) 


import os 
print(os.path.exists("arav.jpg"))