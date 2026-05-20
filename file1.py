p=input("Enter file name you want to open:")
c=input("Enter content: ")
f=open(p,'w')
f.write(c)
f.close()
f=open(p,'r')
print(f.read())
f.close
