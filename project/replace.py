import re
a="what is your name"
b=input("enter your choice: ").lower()
if b=="s":
    f=input("enter the word you search: ")
    g=re.search(f,a)
    print(g)
else:
    f=input("enter the word you replace:")
    g=re.sub("what is your name",f,a)
    print(g)
        
