'''shallow copies only outer object'''
'''deep copies nested objected also'''
'''ex using slicing'''
a=[[1,2],[3,4]]
b=a[:]
b[0][0]=99
print(a)
print(b)