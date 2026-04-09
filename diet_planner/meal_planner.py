import pandas as pd
import math

foods = pd.read_csv("foods.csv")

# macro targets
target_protein = float(input("Enter required protein (g): "))
target_carbs = float(input("Enter required carbs (g): "))
target_fat = float(input("Enter required fat (g): "))

# helper function to get nutrition
def get_food(food_name):
    return foods[foods["food"] == food_name].iloc[0]


# -------- BREAKFAST --------
oats = get_food("oats")
milk = get_food("milk")
egg = get_food("egg")
banana = get_food("banana")

oats_serv = 2
milk_serv = 1
banana_serv = 1

protein_b = oats_serv*oats.protein + milk_serv*milk.protein + banana_serv*banana.protein
carbs_b = oats_serv*oats.carbs + milk_serv*milk.carbs + banana_serv*banana.carbs
fat_b = oats_serv*oats.fat + milk_serv*milk.fat + banana_serv*banana.fat

# eggs to help reach protein
egg_serv = math.ceil((target_protein*0.25 - protein_b) / egg.protein)
if egg_serv < 1:
    egg_serv = 1

protein_b += egg_serv*egg.protein
carbs_b += egg_serv*egg.carbs
fat_b += egg_serv*egg.fat


# -------- LUNCH --------
rice = get_food("rice")
chicken = get_food("chicken breast")

rice_serv = 2
chicken_serv = math.ceil((target_protein*0.35) / chicken.protein)

protein_l = rice_serv*rice.protein + chicken_serv*chicken.protein
carbs_l = rice_serv*rice.carbs
fat_l = rice_serv*rice.fat + chicken_serv*chicken.fat


# -------- SNACK --------
bread = get_food("bread")
peanut = get_food("peanut butter")
milk2 = get_food("milk")

bread_serv = 2
peanut_serv = 1
milk_serv2 = 1

protein_s = bread_serv*bread.protein + peanut_serv*peanut.protein + milk_serv2*milk2.protein
carbs_s = bread_serv*bread.carbs + peanut_serv*peanut.carbs + milk_serv2*milk2.carbs
fat_s = bread_serv*bread.fat + peanut_serv*peanut.fat + milk_serv2*milk2.fat


# -------- DINNER --------
paneer = get_food("paneer")
egg2 = get_food("egg")

paneer_serv = math.ceil((target_protein*0.25) / paneer.protein)
egg_serv2 = 2

protein_d = paneer_serv*paneer.protein + egg_serv2*egg2.protein
carbs_d = paneer_serv*paneer.carbs + egg_serv2*egg2.carbs
fat_d = paneer_serv*paneer.fat + egg_serv2*egg2.fat


# -------- TOTALS --------
protein_total = protein_b + protein_l + protein_s + protein_d
carbs_total = carbs_b + carbs_l + carbs_s + carbs_d
fat_total = fat_b + fat_l + fat_s + fat_d


# -------- OUTPUT --------
print("\n====== FULL DAY DIET PLAN ======\n")

print("Breakfast")
print(f"Oats: {oats_serv*40} g")
print(f"Milk: {milk_serv*250} ml")
print(f"Banana: {banana_serv}")
print(f"Eggs: {egg_serv}\n")

print("Lunch")
print(f"Rice: {rice_serv*100} g cooked")
print(f"Chicken breast: {chicken_serv*100} g\n")

print("Snack")
print(f"Bread: {bread_serv} slices")
print(f"Peanut butter: {peanut_serv} tbsp")
print(f"Milk: {milk_serv2*250} ml\n")

print("Dinner")
print(f"Paneer: {paneer_serv*100} g")
print(f"Eggs: {egg_serv2}\n")

print("------ Nutrition Summary ------")
print("Protein:", round(protein_total), "g")
print("Carbs:", round(carbs_total), "g")
print("Fat:", round(fat_total), "g")

#rotein: 156 g
#Fat: 70 g
#Carbs: 247 g