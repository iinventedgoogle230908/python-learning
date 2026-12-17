# My First Python Program
#koko grading system
# STUDENT GRADE MANAGEMENT SYSTEM

print("=" * 45)
print("       STUDENT GRADE MANAGEMENT SYSTEM")
print("=" * 45)

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
subjects = ["Python", "Mathematics", "Physics", "Chemistry", "English"]
marks = []

print("\nEnter marks out of 100:")

for subject in subjects:
    while True:
        try:
            mark = float(input(f"{subject}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")
total = sum(marks)
percentage = total / len(subjects)
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"
if all(mark >= 35 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"
print("\n" + "=" * 45)
print("               STUDENT REPORT CARD")
print("=" * 45)

print("Student Name :", name)
print("Roll Number  :", roll_no)

print("-" * 45)
print(f"{'Subject':<20}{'Marks':>15}")
print("-" * 45)

for subject, mark in zip(subjects, marks):
    print(f"{subject:<20}{mark:>15.2f}")

print("-" * 45)
print(f"Total Marks  : {total:.2f}/500")
print(f"Percentage   : {percentage:.2f}%")
print(f"Grade        : {grade}")
print(f"Result       : {result}")
print("=" * 45)

print("Thank you for using the koko gradingsystem!")
