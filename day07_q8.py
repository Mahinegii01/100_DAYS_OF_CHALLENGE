text = input("enter a string:")
letters = 0 
digit = 0 
special = 0 

for ch in text:
    if ch.isalpha():
        letters = letters + 1
    elif ch.isdigit():
        digit = digit + 1 
    else:
        special = special + 1 

print("Letters:",letters)
print("Digit:",digit)
print("Special character:",special)
