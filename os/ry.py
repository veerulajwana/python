import os
a=os.name
print(a)
if a == "nt":
    os.system("ipconfig")
else:
    os.system("ifconfig")    