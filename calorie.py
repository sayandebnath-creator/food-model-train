CALORIE_DB = {
    "pizza": 2.66,   # calories per gram
    "burger": 2.95,
    "rice": 1.30
}

def estimate_calories(food, grams):
    return round(CALORIE_DB[food] * grams)
