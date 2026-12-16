#calculate the simple interest
#formulae: p*r*t/100
p = float(input("enter the principal amount:"))
r = float(input("enter the rate of interest:"))
t = float(input("enter the time in years:"))
si = p * r * t/100
amount = p + si 
print("simple interest:",si)
print("total amount:",amount)
