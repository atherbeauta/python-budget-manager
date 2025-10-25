import csv
import math

def read_food_data(filename):
    """Read food data from a CSV file and return a dictionary of food: calories."""
    foods = {}
    with open(filename, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            foods[row["food"]] = float(row["calories"])
    return foods

def calculate_total_calories(food_data, selected_foods):
    """Calculate the total calories from a list of selected foods."""
    total = sum(food_data.get(food, 0) for food in selected_foods)
    return total

def give_health_advice(total_calories):
    """Return a message based on calorie intake."""
    if total_calories < 1800:
        return "You might need more energy today!"
    elif 1800 <= total_calories <= 2500:
        return "Perfect! You're within the healthy range."
    else:
        return "You may have consumed too many calories today."

def main():
    print("🍎 Nutrition Tracker 🍎")
    data = read_food_data("data.csv")

    print("Available foods:")
    for food in data:
        print("-", food)

    chosen = input("Enter foods eaten today, separated by commas: ").split(",")
    chosen = [c.strip() for c in chosen]

    total = calculate_total_calories(data, chosen)
    print(f"\nTotal calories: {total}")
    print(give_health_advice(total))

if __name__ == "__main__":
    main()
