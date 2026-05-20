import os
name =input("enter your directory: ")
if os.path.exists(name):
    f=os.listdir(name)
    print(f)
else:
    print("path/directory is not exist")    