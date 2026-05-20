import os
a=input("Enter file name:")
if os.path.exists(a):
    print("File exist")
else:
    print("Path is not valid")