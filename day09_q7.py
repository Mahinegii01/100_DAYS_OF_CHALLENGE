# highest number 
students = {
    "Aman": 67,
    "Karan": 95,
    "Neha": 89
}
top_student = max(students,key=students.get)

print("Top_student:",top_student)
print("Marks:",students[top_student])
