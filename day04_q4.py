#calculator 
a= float(input("enter first number:"))
b = float(input("enter second number:"))
operator = input("enter operator(+,-,*,/):")
if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    result = a / b
print("result:", result)