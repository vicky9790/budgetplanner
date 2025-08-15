import random
import math

print("Heyy! Welcome to Budget Planner—let’s help you make every rupee count! 🌟")

# Ask user type
user_type = input("Are you planning for a Bachelor lifestyle or Family? (Type 'bachelor' or 'family'): ").lower()

# Initialize budget variables and portions
total_budget = 0
rent = 0
utilities = 0
food_budget = 0

father_portion = mother_portion = son_portion = daughter_portion = 0

if user_type == "bachelor":
    # Number of bachelors and per person budget
    people = int(input("How many bachelors will live together? "))
    budget_per_person = int(input("Enter your desired total monthly budget per person (₹): "))
    total_budget = budget_per_person * people

    # Ask for rent and utilities, subtract from total budget
    rent = int(input(f"Enter the total monthly rent for the place (₹): "))
    utilities = int(input(f"Estimate monthly utilities (electricity, water, internet) cost (₹): "))
    
    remaining_budget = total_budget - rent - utilities
    if remaining_budget < 0:
        print("Warning: Rent and utilities exceed your total budget. Consider adjusting your budget.")
        remaining_budget = 0

    food_budget = min(remaining_budget, int(total_budget * 0.5))

    # Portions for bachelors: assume equal portions per person
    father_portion = 7 * people
    mother_portion = son_portion = daughter_portion = 0

elif user_type == "family":
    sons = int(input("How many sons? "))
    daughters = int(input("How many daughters? "))
    
    home_type = input("Do you live in (1) rented home or (2) own home? Enter 1 or 2: ")
    
    print("Enter monthly income details:")
    father_income = mother_income = sons_income = daughters_income = 0
    sons_student_fee = daughters_student_fee = 0

    father_working = input("  Is father working? (yes/no): ").lower()
    if father_working == "yes":
        father_income = int(input("  Father's monthly income (₹): "))

    mother_working = input("  Is mother working? (yes/no): ").lower()
    if mother_working == "yes":
        mother_income = int(input("  Mother's monthly income (₹): "))

    for i in range(1, sons+1):
        role = input(f"For son {i}, student or working? (1=student, 2=working): ")
        if role == "1":
            annual_fee = int(input("  Enter annual fee (₹): "))
            sons_student_fee += annual_fee / 12
        elif role == "2":
            monthly_income = int(input("  Enter monthly income (₹): "))
            sons_income += monthly_income

    for i in range(1, daughters+1):
        role = input(f"For daughter {i}, student or working? (1=student, 2=working): ")
        if role == "1":
            annual_fee = int(input("  Enter annual fee (₹): "))
            daughters_student_fee += annual_fee / 12
        elif role == "2":
            monthly_income = int(input("  Enter monthly income (₹): "))
            daughters_income += monthly_income

    total_income = father_income + mother_income + sons_income + daughters_income
    total_student_fee = sons_student_fee + daughters_student_fee

    net_income = total_income - total_student_fee
    print(f"\nTotal family monthly income: ₹{total_income}")
    print(f"Monthly fees deducted for students: ₹{total_student_fee:.2f}")
    print(f"Net usable income after fees: ₹{net_income:.2f}")
    
    if home_type == "1":
        rent = int(input("Enter your monthly rent amount (₹): "))
        utilities = int(input("Estimate monthly utilities (electricity, water, internet) cost (₹): "))
    else:
        rent = 0
        utilities = int(input("Estimate monthly utilities and maintenance cost (₹): "))

    total_budget = net_income
    remaining_budget = total_budget - rent - utilities
    if remaining_budget < 0:
        print("Warning: Rent/maintenance and utilities exceed your net income. Consider adjusting your expenses.")
        remaining_budget = 0

    food_budget = min(remaining_budget, int(net_income * 0.4))

    father_portion = 7
    mother_portion = 5
    son_portion = 3 * sons
    daughter_portion = 3 * daughters

    savings = net_income - (rent + utilities + food_budget)
    if savings < 0:
        savings = 0

else:
    print("Invalid user type entered. Exiting program.")
    exit()

# Prices per item (₹)
prices = {
    "idli": 2, 
    "dosa": 5, 
    "upma": 30, 
    "poha": 25, 
    "paratha": 10,
    "vada": 5,
    "bread_omelette": 15,
    "medu_vada": 5,
    "cornflakes_with_milk": 20,
    "chutney": 12,
    "sambar_rice": 90,
    "beans_curry": 30,
    "vegetable_curry": 40,
    "raita_rice": 40,
    "curd_rice": 50,
    "chole_rice": 80,
    "vegetable_pulao": 80,
    "rajma_rice": 70,
    "bisibele_bath": 70,
    "chapati": 5,
    "dal": 30,
    "paneer_curry": 60,
    "khichdi": 50,
    "chicken_curry_rice": 150,
    "mutton_curry_rice": 200,
    "fish_curry_rice": 180,
    "egg_curry_rice": 90,
    "chicken_fry_chapati": 160,
    "fish_fry_rice": 170,
    "egg_bhurji_chapati": 95,
    "mutton_steak_rice": 210
}

ingredients = {
    "idli": ["Rice flour", "Urad dal", "Coconut", "Green chillies"],
    "dosa": ["Rice flour", "Urad dal", "Fenugreek seeds"],
    "upma": ["Semolina", "Vegetables", "Mustard seeds"],
    "poha": ["Flattened rice", "Peanuts", "Green chillies"],
    "paratha": ["Wheat flour", "Potatoes", "Spices", "Oil"],
    "vada": ["Urad dal", "Spices", "Oil"],
    "bread_omelette": ["Bread", "Eggs", "Onions", "Oil"],
    "medu_vada": ["Urad dal", "Spices", "Oil"],
    "cornflakes_with_milk": ["Cornflakes", "Milk", "Sugar"],
    "lunch": ["Rice", "Lentils", "Mixed vegetables", "Beans", "Spices"],
    "raita_rice": ["Rice", "Curd", "Spices", "Vegetables"],
    "curd_rice": ["Rice", "Curd", "Mustard seeds", "Chillies"],
    "chole_rice": ["Chickpeas", "Rice", "Spices"],
    "vegetable_pulao": ["Rice", "Mixed vegetables", "Spices"],
    "rajma_rice": ["Rajma", "Rice", "Spices"],
    "bisibele_bath": ["Rice", "Toor dal", "Mixed vegetables", "Spices"],
    "vegetable_curry": ["Vegetables", "Onion", "Tomato", "Spices"],
    "chapati": ["Wheat flour", "Water", "Salt"],
    "dal": ["Lentils", "Onion", "Tomato", "Spices"],
    "paneer_curry": ["Paneer", "Cream", "Tomato", "Spices"],
    "khichdi": ["Rice", "Moong dal", "Turmeric", "Ghee"],
    "chicken_curry_rice": ["Chicken", "Rice", "Onion", "Tomato", "Spices"],
    "mutton_curry_rice": ["Mutton", "Rice", "Onion", "Tomato", "Spices"],
    "fish_curry_rice": ["Fish", "Rice", "Onion", "Tomato", "Spices"],
    "egg_curry_rice": ["Eggs", "Rice", "Onion", "Tomato", "Spices"],
    "chicken_fry_chapati": ["Chicken", "Wheat flour", "Oil", "Spices"],
    "fish_fry_rice": ["Fish", "Rice", "Oil", "Spices"],
    "egg_bhurji_chapati": ["Eggs", "Wheat flour", "Oil", "Spices"],
    "mutton_steak_rice": ["Mutton", "Rice", "Oil", "Spices"]
}

breakfast_options = [
    "idli", "dosa", "upma", "poha",
    "paratha", "vada", "bread_omelette", "medu_vada", "cornflakes_with_milk"
]

lunch_options_veg = [
    "sambar_rice", "beans_curry", "vegetable_curry", 
    "raita_rice", "curd_rice", "chole_rice", "vegetable_pulao", "rajma_rice",
    "bisibele_bath"
]

dinner_options_veg = [
    "chapati_dal", "chapati_vegetable",
    "paratha_dal", "paneer_curry", "khichdi", "vegetable_pulao"
]

lunch_options_nonveg = [
    "chicken_curry_rice", "mutton_curry_rice", "fish_curry_rice", "egg_curry_rice"
]

dinner_options_nonveg = [
    "chicken_fry_chapati", "fish_fry_rice", "egg_bhurji_chapati", "mutton_steak_rice"
]

def calculate_breakfast_cost(dish):
    total_portion = father_portion + mother_portion + son_portion + daughter_portion
    if dish in ["idli", "dosa"]:
        return total_portion * prices[dish] + prices["chutney"]
    elif dish in ["bread_omelette", "medu_vada", "vada", "cornflakes_with_milk"]:
        # Estimate servings sum of family members converted approx
        servings = (father_portion // 7 + mother_portion // 5 + son_portion // 3 + daughter_portion // 3)
        return prices[dish] * max(servings,1)
    else:
        return prices[dish] * 4  # generic 4 servings for others

def calculate_lunch_cost(dish):
    if dish in lunch_options_veg:
        if dish == "sambar_rice":
            return prices[dish]
        elif dish in ["beans_curry", "vegetable_curry", "raita_rice", "curd_rice", "bisibele_bath"]:
            return prices["sambar_rice"] + prices[dish]
        else:
            return prices[dish]
    else:
        return prices.get(dish, 0)

def calculate_dinner_cost(dish):
    total_chapatis = math.ceil((father_portion + mother_portion + son_portion + daughter_portion) / 2)
    if dish == "chapati_dal":
        return total_chapatis * prices["chapati"] + prices["dal"]
    elif dish == "chapati_vegetable":
        return total_chapatis * prices["chapati"] + prices["vegetable_curry"]
    elif dish == "paratha_dal":
        return prices["paratha"] * 4 + prices["dal"]
    elif dish == "paneer_curry":
        return total_chapatis * prices["chapati"] + prices["paneer_curry"]
    elif dish == "khichdi":
        return prices["khichdi"]
    elif dish == "vegetable_pulao":
        return prices["vegetable_pulao"]
    else:
        return prices.get(dish, 0)

print(f"\nBudget Summary:")
print(f"Total Monthly Income/Budget: ₹{total_budget}")
print(f"Rent: ₹{rent}")
print(f"Utilities: ₹{utilities}")
print(f"Allocated Food Budget: ₹{food_budget}")
if user_type == "family":
    print(f"Estimated monthly savings: ₹{savings}")

# Ask cooking or hotel choice
meal_choice = input("\nWill you be cooking at home or eating out? (Type 'cook' or 'hotel'): ").lower()

total_food_cost = 0

for day in range(1, 31):
    is_sunday = (day % 7 == 0)
    breakfast = random.choice(breakfast_options)
    if is_sunday:
        lunch = random.choice(lunch_options_nonveg)
        dinner = random.choice(dinner_options_nonveg)
    else:
        lunch = random.choice(lunch_options_veg)
        dinner = random.choice(dinner_options_veg)

    if meal_choice == "hotel":
        b_cost = calculate_breakfast_cost(breakfast) * 1.5  # hotel meals approx 50% costlier than cooking
        l_cost = calculate_lunch_cost(lunch) * 1.5
        d_cost = calculate_dinner_cost(dinner) * 1.5
        total_food_cost += (b_cost + l_cost + d_cost)

        print(f"\nDay {day} Menu (Hotel):")
        print(f"  Breakfast: {breakfast.replace('_', ' ').capitalize()} (Est. cost: ₹{b_cost:.2f})")
        print(f"  Lunch: {lunch.replace('_', ' ').capitalize()} (Est. cost: ₹{l_cost:.2f})")
        print(f"  Dinner: {dinner.replace('_', ' ').capitalize()} (Est. cost: ₹{d_cost:.2f})")
        if is_sunday:
            print("  🎉 Sunday non-veg special! Enjoy your meal! 🎉")
        print(f"  Total daily food cost: ₹{(b_cost + l_cost + d_cost):.2f}")

    else:  # cooking at home
        b_cost = calculate_breakfast_cost(breakfast)
        l_cost = calculate_lunch_cost(lunch)
        d_cost = calculate_dinner_cost(dinner)
        total_food_cost += (b_cost + l_cost + d_cost)

        # Show ingredients
        ingr_breakfast = ingredients.get(breakfast, [])
        if breakfast in ["idli", "dosa"]:
            ingr_breakfast += ["Chutney"]

        ingr_lunch = []
        if lunch in lunch_options_veg:
            ingr_lunch = ingredients["lunch"]
            if lunch != "sambar_rice":
                ingr_lunch += ingredients.get(lunch, [])
        else:
            ingr_lunch = ingredients.get(lunch, [])

        ingr_dinner = []
        if dinner in dinner_options_veg:
            if dinner == "chapati_dal":
                ingr_dinner = ingredients["chapati"] + ingredients["dal"] if isinstance(ingredients["chapati"], list) else ["Wheat flour"] + ingredients["dal"]
            elif dinner == "chapati_vegetable":
                ingr_dinner = ingredients["chapati"] + ingredients["vegetable_curry"] if isinstance(ingredients["chapati"], list) else ["Wheat flour"] + ingredients["vegetable_curry"]
            elif dinner == "paratha_dal":
                ingr_dinner = ingredients.get("paratha", ["Wheat flour", "Potatoes"]) + ingredients["dal"]
            elif dinner == "paneer_curry":
                ingr_dinner = ingredients["chapati"] + ingredients["paneer_curry"]
            else:
                ingr_dinner = ingredients.get("khichdi", [])
        else:
            ingr_dinner = ingredients.get(dinner, [])

        print(f"\nDay {day} Menu (Cooking at home):")
        print(f"  Breakfast: {breakfast.replace('_', ' ').capitalize()} (Est. cost: ₹{b_cost})")
        print(f"    Ingredients: {', '.join(ingr_breakfast)}")

        print(f"  Lunch: {lunch.replace('_', ' ').capitalize()} (Est. cost: ₹{l_cost})")
        print(f"    Ingredients: {', '.join(ingr_lunch)}")

        print(f"  Dinner: {dinner.replace('_', ' ').capitalize()} (Est. cost: ₹{d_cost})")
        print(f"    Ingredients: {', '.join(ingr_dinner)}")

        if is_sunday:
            print("  🎉 Sunday non-veg special! Enjoy your meal! 🎉")

        print(f"  Total daily food cost: ₹{b_cost + l_cost + d_cost}")

print(f"\nTotal estimated food cost for the month: ₹{total_food_cost:.2f}")

if total_food_cost <= food_budget:
    print("Great! Your meal plan fits within your food budget.")
else:
    print(f"Warning: Your estimated food cost exceeds your allocated food budget by ₹{total_food_cost - food_budget:.2f}. Consider adjusting your meals or portions.")

remaining_after_food = food_budget - total_food_cost
total_remaining = total_budget - (rent + utilities + total_food_cost)

print(f"\nFinal Summary:")
print(f"Remaining money after food expenses: ₹{remaining_after_food if remaining_after_food > 0 else 0}")
print(f"Total remaining money after all expenses (rent, utilities, food): ₹{total_remaining if total_remaining > 0 else 0}")
if user_type == "family":
    print(f"Estimated savings this month: ₹{savings if savings > 0 else 0}")
else:
    print("Consider saving the remaining budget to build your financial goals!")

print("\nThank you for using Budget Planner! Live smart and save well! 🎉")
