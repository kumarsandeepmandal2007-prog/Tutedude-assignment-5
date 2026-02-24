# Task 1: Create a Dictionary of Student Marks

# Creating dictionary
student_marks = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78
}

# Taking input from user
name = input("Enter the student's name: ")

# Checking if student exists
if name in student_marks:
    print(f"{name}'s marks: {student_marks[name]}")
else:
    print("Student not found.")