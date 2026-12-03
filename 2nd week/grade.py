
scores = input("Enter student scores: ")

# Convert input into a list
scores = eval(scores)

# Create an empty list for grades
grades = []

# Check each score
for score in scores:

    if score >= 90:
        grade = "A"

    elif score >= 80:
        grade = "B"

    elif score >= 70:
        grade = "C"

    elif score >= 60:
        grade = "D"

    else:
        grade = "F"

    grades.append(grade)

# Display scores and grades
print("\nStudent Results")

for i in range(len(scores)):
    print(f"Score: {scores[i]:.1f} - Grade: {grades[i]}")
