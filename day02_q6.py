#swap the value of two variables without using a third variable
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
a,b = b,a
print("After swapping:")
print("A =", a)
print("B =", b)
