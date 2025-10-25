from project import read_food_data, calculate_total_calories, give_health_advice

def test_calculate_total_calories():
    data = {"Apple": 95, "Bread": 80, "Milk": 120}
    total = calculate_total_calories(data, ["Apple", "Bread"])
    assert total == 175

def test_give_health_advice():
    assert give_health_advice(1600) == "You might need more energy today!"
    assert give_health_advice(2000) == "Perfect! You're within the healthy range."
    assert give_health_advice(3000) == "You may have consumed too many calories today."
