import re
r=input("enter your password: ")
t=0
rj=len(r)
if rj<8:
    print("password is very short")
if not re.search('[A-Z]',r):
    t+=1
if not re.search('[a-z]',r):
    t+=1
if not re.search("[0-9]",r):
    t+=1
if not re.search("!@#$%^&*()_+",r):
    t+=1



if t<2:
    print("password is very weak")
elif t<3:
    print("password is weak")
elif t<4:
    print("password is good")
else:
    print("password is strong")                                