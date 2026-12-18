#check whether it is an alphabet, digit, or special character
ch = input("enter any character:")
if ch.isalpha():
    print(ch,"is an alphabet")
elif ch.isdigit():
    print(ch,"is a digit")
else:
    print(ch,"is a special character")
    