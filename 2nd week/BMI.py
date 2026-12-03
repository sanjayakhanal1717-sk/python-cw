
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in metres: "))

# Calculate BMI
bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "Underweight"

elif bmi < 25:
    category = "Normal weight"

elif bmi < 30:
    category = "Overweight"

else:
    category = "Obese"

print("\n BMI REPORT")
print(f"Your weight: {weight:.2f} kg")
print(f"Your height: {height:.2f} metres")
print(f"Your BMI score: {bmi:.2f}")
print(f"BMI Interpretation: {category}")
