#reverse without splicing 
text = input("enter a string:")
reverse = ""
for ch in text:
    reverse = ch + reverse 

print("Reverse:",reverse)
