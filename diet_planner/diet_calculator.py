# Gym Diet Recommendation System
# Calculates BMR, Calories, and Macronutrients

# -------- USER INPUT --------
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (cm): "))
age = int(input("Enter your age: "))
gender = input("Enter your gender (male/female): ").lower()

# -------- BMR CALCULATION --------
if gender == "male":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
elif gender == "female":
    bmr = 10 * weight + 6.25 * height - 5 * age - 161
else:
    print("Invalid gender entered.")
    exit()

print("\nYour BMR:", round(bmr), "calories")

# -------- ACTIVITY LEVEL --------
print("\nSelect your activity level:")
print("1 - Sedentary")
print("2 - Light Exercise")
print("3 - Moderate Exercise")
print("4 - Heavy Exercise")

choice = int(input("Enter choice (1-4): "))

if choice == 1:
    activity = 1.2
elif choice == 2:
    activity = 1.375
elif choice == 3:
    activity = 1.55
elif choice == 4:
    activity = 1.725
else:
    print("Invalid choice.")
    exit()

# -------- DAILY CALORIES --------
daily_calories = bmr * activity
print("\nMaintenance Calories:", round(daily_calories), "kcal")

# -------- FITNESS GOAL --------
goal = input("\nEnter your goal (bulking / fatloss / maintenance): ").lower()

if goal == "bulking":
    daily_calories += 400
elif goal == "fatloss":
    daily_calories -= 400
elif goal == "maintenance":
    pass
else:
    print("Invalid goal.")
    exit()

print("\nRecommended Daily Calories:", round(daily_calories), "kcal")

# -------- MACRONUTRIENT CALCULATION --------

# Protein: 2g per kg body weight
protein = weight * 2

# Fat: 0.9g per kg body weight
fat = weight * 0.9

# Calories from protein and fat
protein_cal = protein * 4
fat_cal = fat * 9

# Remaining calories go to carbs
remaining_cal = daily_calories - (protein_cal + fat_cal)

carbs = remaining_cal / 4

print("\n------ Daily Nutrition Targets ------")
print("Protein:", round(protein), "g")
print("Fat:", round(fat), "g")
print("Carbs:", round(carbs), "g")