text = input("enter a sentence:")
new_txt = ""
for ch in text:
    if ch != " ":
        new_txt = new_txt + ch

print("without spaces:",new_txt)