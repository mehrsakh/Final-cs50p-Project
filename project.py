
def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate BMI using the formula: BMI = weight(kg) / (height(m))^2
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive numbers.")
    return round(weight / (height ** 2), 2)


def interpret_bmi(bmi: float, gender: str) -> str:
    """
    Interpret BMI result and return a personalized message.
    """
    if gender.lower() not in ["male", "female"]:
        raise ValueError("Gender must be 'male' or 'female'.")

    if bmi < 18.5:
        return f"{'Ms.' if gender == 'female' else 'Mr.'}, you are underweight. Consider eating more nutritious meals"
    elif 18.5 <= bmi < 25:
        return f" Congratulations {'Ms.' if gender == 'female' else 'Mr.'}! Your BMI is normal and you are in great shape!"
    elif 25 <= bmi < 30:
        return f" You are slightly overweight. Increasing your daily activity could help."
    else:
        return f" Your BMI indicates obesity. It's recommended to consult a doctor or nutritionist."


def get_health_tip(bmi: float) -> str:
    """
    Provide a health tip based on the user's BMI.
    """
    if bmi < 18.5:
        return "Try to include more protein and healthy fats in your diet "
    elif 18.5 <= bmi < 25:
        return "Keep up your balanced diet and regular workouts "
    elif 25 <= bmi < 30:
        return "Try 30 minutes of walking or light exercise every day "
    else:
        return "Avoid processed foods and consider a personalized fitness plan "


def main():
    print(" Welcome to BMI Analyzer !")
    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (m): "))
        gender = input("Enter your gender (male/female): ")

        bmi = calculate_bmi(weight, height)
        print(f"\nYour BMI is: {bmi}")
        print(interpret_bmi(bmi, gender))
        print(f"Health Tip: {get_health_tip(bmi)}")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
