
# Student Marks Management System

# Step 1: Student Name
name = input("Enter student name: ")

# Step 2: Enter 5 Subjects Marks
marks = []

for i in range(5):
    m = int(input("Enter subject marks: "))
    marks.append(m)

# Step 3: Calculate Total
total = sum(marks)

# Step 4: Calculate Percentage
percentage = total / 5

# Step 5: Display Student Details
print("\n----- STUDENT RESULT -----")

print("Student Name:", name)
print("Subject Marks:", marks)
print("Total Marks:", total)
print("Percentage:", percentage)

# Step 6: Check Result
if min(marks) >= 33:
    print("Result: PASS")
else:


output:


Enter student name: Rahul
Enter subject marks: 80
Enter subject marks: 75
Enter subject marks: 90
Enter subject marks: 85
Enter subject marks: 70

----- STUDENT RESULT -----
Student Name: Rahul
Subject Marks: [80, 75, 90, 85, 70]
Total Marks: 400
Percentage: 80.0
Result: PASS
Grade: B
    print("Result: FAIL")

# Step 7: Grade
if min(marks) < 33:
    print("Grade: F")
elif percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
else:
    print("Grade: D")


