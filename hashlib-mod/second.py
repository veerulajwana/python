import hashlib
r=input("do you want to stop pass: ")
fl=False
l=[]
if r == 'yes':
    p=input("Enter your password:").encode()
    ph=hashlib.md5(p).hexdigest()
    f=open('test.txt','a')
    f.writelines(f"{ph}\n")
    f.close()
else:
    p=hashlib.md5(input("Enter password:").encode()).hexdigest()
    f=open('test.txt','r')
    c=f.read()
    for i in c.split():
        l.append(i)

    for i in l:
        if i==p:
            print("password is correct")
            fl=True
    
    if fl==False:
        print("Wrong password")
