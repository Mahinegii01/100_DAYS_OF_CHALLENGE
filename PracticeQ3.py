#find smallest of three numbers 
a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third number:"))
if a<b and a<c:
    print(a,"is the smallest")
elif b<a and b<c:
    print(b,"is the smallest")
else:
    print(c,"is the smallest")