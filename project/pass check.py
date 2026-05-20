correct_password = "veeru123"
attempts = 3
while attempts >0:
    user_password = input("enter your password: ")
    if user_password == correct_password:
        print("access granted")
        break


    else:
        attempts -= 1
        print("incorrect! attempt left:",attempts)
    if attempts == 0:
        print("access denied")    