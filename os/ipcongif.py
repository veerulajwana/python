import os
f = input("enter your folder: ")
fl=False
a = os.listdir(f)
for i in a:
    if i.endswith(".bat"):
        print(f"folder {i} in found suspecious file")
        fl=True
    if i.endswith(".exe"):
         print(f"folder {i} in found suspecious file")
         fl=True    
if fl==False:
        print("folder in not suspecious file")    