# bmi_calculator.py
# Author: Your Name
# Date: October 2025
# Description: A simple BMI (Body Mass Index) calculator for Hacktoberfest 🎃
# Calculates and classifies BMI based on height and weight input.

def calculate_bmi(weight, height):
    """
    Calculate BMI = weight (kg) / (height (m))^2
    """
    try:
        bmi = weight / (height ** 2)
        return round(bmi, 2)
    except ZeroDivisionError:
        return None

def classify_bmi(bmi):
    """
    Classify BMI based on WHO categories.
    """
    if bmi is None:
        return "⚠️ Invalid height."
    elif bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("⚖️ Welcome to the BMI Calculator!")
    try:
        weight = float(input("Enter your weight in kilograms (kg): "))
        height = float(input("Enter your height in meters (m): "))

        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        if bmi is not None:
            print(f"\nYour BMI is: {bmi}")
            print(f"Category: {category}")
        else:
            print("⚠️ Please enter valid height and weight values.")
    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

if __name__ == "__main__":
    main()
