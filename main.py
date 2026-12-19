
# STUDENT GRADE CALCULATOR
# Project 01 - Daniel Ayonni

print("================================")
print("      STUDENT GRADE CALCULATOR")
print("================================")

# Get student name
name = input("Enter student name: ")

subjects = ["Maths", "English", "Physics", "Programming"]
scores = []

# Collect scores
for subject in subjects:
    while True:
        try:
            score = float(input(f"Enter score for {subject}: "))

            if 0 <= score <= 100:
                scores.append(score)
                break
            else:
                print("Enter a score between 0 and 100.")

        except ValueError:
            print("Invalid input. Enter a number.")

# Calculate results
total = sum(scores)
average = total / len(subjects)

# Determine grade
if average >= 70:
    grade = "A"
    remark = "Excellent performance!"
elif average >= 60:
    grade = "B"
    remark = "Very good performance!"
elif average >= 50:
    grade = "C"
    remark = "Good performance!"
elif average >= 45:
    grade = "D"
    remark = "Fair performance."
else:
    grade = "F"
    remark = "Keep working hard."

# Display results
print("\n========== RESULTS ==========")
print(f"Student Name: {name}")

for subject, score in zip(subjects, scores):
    print(f"{subject}: {score}")

print("-----------------------------")
print(f"Total Score: {total}")
print(f"Average: {average:.2f}%")
print(f"Grade: {grade}")
print(f"Remark: {remark}")
print("=============================")
