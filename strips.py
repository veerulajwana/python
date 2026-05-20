import hashlib
import re
p=input("can you store the pass: ")
fl=False 
l=[]
if p == "yes":
    p=input("enter your pass: ")
    r=len(p)
    if r<8:
        print("password is very short")
    elif not re.search("[A-Z]",p):
        print("password in upper case")
    elif not re.search('[a-z]',p):
        print("password in smaller case")
    elif not re.search('[0-9]',p):
        print("password in number")
    elif not re.search('[!@#$%^&*()_+]',p):
        print("password in special charactor")
    else:
        print("password is strong")    
        pe=hashlib.md5(p.encode()).hexdigest()
        print("password is strong and its stored")                  
        f=open("test.txt",'a')
        f.write(f"{pe}\n")
        f.close()
else:
    p=input("enter your pass: ").encode()
    ph=hashlib.md5(p).hexdigest()
    f=open("test.txt",'r')
    c=f.read()
    for i in c.split():
        l.append(i)
    for i in l:
        if i == ph:
            print("password is correct")
            fl=True
    if fl==False:
        print("Wrong password")     
