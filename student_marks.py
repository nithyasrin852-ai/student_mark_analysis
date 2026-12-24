# Student Marks Analysis System

print("===================================")
print("   STUDENT MARKS ANALYSIS SYSTEM")
print("===================================")

# Student details
name = input("Enter Student Name: ")

# Subject marks
subjects = ["Python", "Maths", "English", "Computer Science", "Data Science"]

marks = []

for subject in subjects:
    mark = float(input("Enter " + subject + " marks: "))
    marks.append(mark)

# Calculate total and average
total = sum(marks)
average = total / len(subjects)

# Calculate grade
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Pass or Fail
if all(mark >= 35 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Student dictionary
student = {
    "Name": name,
    "Marks": marks,
    "Total": total,
    "Average": average,
    "Grade": grade,
    "Result": result
}

# Display report
print("\n===== STUDENT PERFORMANCE REPORT =====")
print("Name:", student["Name"])
print("Marks:", student["Marks"])
print("Total:", student["Total"])
print("Average:", round(student["Average"], 2))
print("Grade:", student["Grade"])
print("Result:", student["Result"])

print("======================================")
