text=input("enter a string:")
if text.isalpha():
    print("only alphabets")
elif text.isdigit():
    print("only digits")
else:
    print("contains special character or mixed data")
