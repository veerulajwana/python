l=[5,2,8,1,6]
second=sorted(set(l))[-2]
l[l.index(second)]=-1
print(l)