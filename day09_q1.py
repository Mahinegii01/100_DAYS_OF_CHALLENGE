# remove duplicates from list 
numbers = [5, 5, 10, 20, 10, 30, 20]
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("Without duplicate:",unique)