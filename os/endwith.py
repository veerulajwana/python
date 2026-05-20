import os 
f=input("enter your folder name: ")
fl=False
a = os.listdir(f)
for i in a:
    if i.endswith(".bat"):
        print(f"the file {i} in found suspecious file")
        fl=True
if fl==False:
    print("not found a suspecious file")