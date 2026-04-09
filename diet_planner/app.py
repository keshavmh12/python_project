import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Smart Diet Planner", page_icon="💪", layout="wide")

# Load dataset
foods = pd.read_csv("foods.csv")
foods.columns = foods.columns.str.strip().str.lower()

st.title("💪 Smart Diet Planner")

st.write("Generate a personalized diet plan based on your body details.")

# -------------------------
# User Inputs
# -------------------------

col1, col2, col3 = st.columns(3)

with col1:
    weight = st.slider("Weight (kg)", 40, 150, 70)

with col2:
    height = st.slider("Height (cm)", 140, 210, 170)

with col3:
    age = st.slider("Age", 15, 60, 25)

gender = st.selectbox("Gender", ["male", "female"])

activity = st.selectbox(
    "Activity Level",
    ["Sedentary", "Light Exercise", "Moderate Exercise", "Heavy Exercise"]
)

goal = st.selectbox(
    "Goal",
    ["maintenance", "bulking", "fatloss"]
)

# -------------------------
# Nutrition Calculation
# -------------------------

def calculate_macros():

    activity_map = {
        "Sedentary": 1.2,
        "Light Exercise": 1.375,
        "Moderate Exercise": 1.55,
        "Heavy Exercise": 1.725
    }

    activity_level = activity_map[activity]

    if gender == "male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    calories = bmr * activity_level

    if goal == "bulking":
        calories += 400
    elif goal == "fatloss":
        calories -= 400

    protein = weight * 2
    fat = weight * 0.9

    protein_cal = protein * 4
    fat_cal = fat * 9

    carbs = (calories - (protein_cal + fat_cal)) / 4

    return calories, protein, carbs, fat

# -------------------------
# Smart Diet Generator
# -------------------------

def generate_diet():

    protein_foods = foods[foods["type"] == "protein"]
    carb_foods = foods[foods["type"] == "carb"]
    fruit_foods = foods[foods["type"] == "fruit"]
    dairy_foods = foods[foods["type"] == "dairy"]
    fat_foods = foods[foods["type"] == "fat"]

    breakfast = [
        random.choice(list(carb_foods["food"])),
        random.choice(list(dairy_foods["food"])),
        random.choice(list(fruit_foods["food"]))
    ]

    lunch = [
        random.choice(list(carb_foods["food"])),
        random.choice(list(protein_foods["food"]))
    ]

    snack = [
        random.choice(list(fruit_foods["food"])),
        random.choice(list(fat_foods["food"]))
    ]

    dinner = [
        random.choice(list(protein_foods["food"])),
        random.choice(list(dairy_foods["food"]))
    ]

    plan = {
        "Breakfast": breakfast,
        "Lunch": lunch,
        "Snack": snack,
        "Dinner": dinner
    }

    return plan

# -------------------------
# Generate Diet Plan
# -------------------------

if st.button("Generate Diet Plan 🚀"):

    calories, protein, carbs, fat = calculate_macros()

    st.subheader("Nutrition Targets")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Calories", round(calories))
    c2.metric("Protein (g)", round(protein))
    c3.metric("Carbs (g)", round(carbs))
    c4.metric("Fat (g)", round(fat))

    chart_data = pd.DataFrame({
        "Macros": ["Protein", "Carbs", "Fat"],
        "Grams": [protein, carbs, fat]
    })

    st.bar_chart(chart_data.set_index("Macros"))

    diet_plan = generate_diet()

    st.subheader("Suggested Daily Diet Plan")

    for meal, food_list in diet_plan.items():

        st.write(f"### {meal}")

        for food in food_list:
            st.write("- ", food)

    st.balloons()