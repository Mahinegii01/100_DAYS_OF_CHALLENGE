# count vowels and consonants 
text = input("enter a string:")
vowels = 0 
consonants = 0 
for ch in text:
    if ch in "aeiouAEIOU":
        vowels = vowels + 1 
    else:
        consonants = consonants +1 
        
print("vowels: ", vowels )
print("consonants: ", consonants)
