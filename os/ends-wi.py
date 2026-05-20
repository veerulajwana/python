import os
f=input("Enter Folder name you want to scan: ")
a=os.listdir(f)
f=False
# print(a)
for i in a:
    if i.endswith(".bat"):
        print(f"The file {i} is maybe suspecious")
        f=True

if f==False:
    print("No suspicous file")