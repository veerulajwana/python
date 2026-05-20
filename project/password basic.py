import re
password=input("enter your password: ")
if len(password)<8:
    print("weak password:to short")
elif not re.search("[A-Z]",password):
    print("weak password:no uppper case letter")
elif not re.search("[a-z]",password):
    print("weak password: no lower case letter")
elif not re.search("[0-9]",password):
    print("weak password: no digit")
elif not re.search("!@#$%^&",password):
    print("weak password: no special character")    
else:
    print("strong password")