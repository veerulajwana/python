try:
    a=int(input("a:"))
    b=int(input("b:"))
    print(a/b)
except ZeroDivisionError:
    print("Division by zero isn't possible")
except KeyboardInterrupt:
    print("\nInvalid key pressed on keyboard")
except ValueError:
    print("\n Please enter the valid number ")
