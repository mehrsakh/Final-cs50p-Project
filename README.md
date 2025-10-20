(https://cs50.harvard.edu/certificates/67ca76d2-17f7-4bc0-a5ac-31913280c310)
# BMI Analyzer
#### Video Demo: (https://youtu.be/2bRwxztIf1Q)
#### Description:
BMI Analyzer is a Python-based health project designed to calculate your Body Mass Index (BMI) and provide personalized health insights.

It allows users to:
- Enter their weight (in kilograms), height (in meters), and gender (male/female).
- Instantly calculate BMI using the formula: BMI = weight / (height^2).
- Receive a friendly, personalized interpretation of their BMI category.
- Get a simple health tip based on their BMI result.

This project is interactive, beginner-friendly, and provides a fun way to track personal health.

#### Project Structure:
- **project.py**: Contains the main program, including `main()`, `calculate_bmi()`, `interpret_bmi()`, and `get_health_tip()`.
- **test_project.py**: Contains pytest unit tests for each of the key functions to ensure correctness.
- **requirements.txt**: Lists external dependencies (currently only `pytest`).
- **README.md**: This documentation file explaining the project.

#### Features:
- Personalized BMI messages based on gender.
- Friendly emojis and motivational messages for a user-friendly experience.
- Graceful error handling for invalid inputs.
- Fully testable functions with pytest.

#### Example Run:
 Welcome to Mehrsa’s BMI Analyzer
Enter your weight (kg): 62
Enter your height (m): 1.65
Enter your gender (male/female): female

Your BMI is: 22.77
Congratulations Ms.! Your BMI is normal and you are in great shape!
Health Tip: Keep up your balanced diet and regular workouts


#### Design Choices:
I wanted my final project to be **personal, friendly, and educational**.
Instead of just showing a number, the program provides:
- Personalized messages depending on gender.
- Health tips relevant to the BMI category.
- Interactive input and clear, motivational outputs.

Each function is **modular and testable**, making the code maintainable and easy to extend.
The project is fully runnable from the terminal without requiring any external setup.

#### Future Improvements:
- Save BMI history in a JSON file to track progress over time.
- Generate visualizations of BMI trends using `matplotlib`.
- Multi-language support (English & Persian).

This project reflects my interest in **Python programming, health, and user experience design**, while fulfilling the CS50P final project requirements.
