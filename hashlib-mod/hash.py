import hashlib
a=input("enter a word: ")
ah=hashlib.md5(a.encode()).hexdigest()
print(ah)
