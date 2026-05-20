t=input("File name:")
r=input("Do you want to append:")
if r == "y":
    g=open(t,'a')
    p=input('enter your contant: ')
    g.write(f"\n{p}")
    g.close()
    g=open(t,'r')
    print(g.read())
    g.close
else:
    g=open(t,'w')
    p-input('enter youir contant: ')
    g.write(f"\n{p}")
    g.close
    g=open(t,'r')
    print(g.read())
    g.close 