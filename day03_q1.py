#calculate the percentage of the marks obtained in five subjects
s1 = float(input("enter the marks obtained in subject 1:"))
s2 = float(input("enter the marks obtained in subject 2:"))
s3 = float(input("enter the marks obtained in subject 3:"))
s4 = float(input("enter the marks obtained in subject 4:"))
s5 = float(input("enter the marks obtained in subject 5:"))

total_marks = s1 + s2 + s3 + s4 + s5
percentage = total_marks/500*100
print("total marks obtained:",total_marks)
print("percentage:",percentage,"%")
