import hashlib
a=input("Enter a word:")
ae=a.encode()
ah=hashlib.md5(ae)
print(ah.hexdigest())