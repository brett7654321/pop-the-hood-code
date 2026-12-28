import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from first_ai import df

clues = ["weight_lbs", "height_inches", "barks"]

# The two troublemakers: a Chihuahua and a Maine Coon
tricky = pd.DataFrame({
    "weight_lbs": [6, 20],
    "height_inches": [7, 14],
    "barks": [1, 0],
})

def test_ten_models(name, data):
    """Train 10 models and count how often each pet is right."""
    chihuahua = maine_coon = 0
    for seed in range(10):
        model = DecisionTreeClassifier(random_state=seed)
        model.fit(data[clues], data["species"])
        answers = model.predict(tricky)
        chihuahua += answers[0] == "Dog"
        maine_coon += answers[1] == "Cat"
    print(f"{name}: Chihuahua {chihuahua}/10, "
          f"Maine Coon {maine_coon}/10")

# TRY 1: add a "barks" clue to the original 20 pets
pets = df.copy()
pets["barks"] = [0] * 10 + [1] * 10
test_ten_models("New clue only        ", pets)

# TRY 2: also add small dogs and big cats to study
extra = pd.DataFrame({
    "weight_lbs": [5, 7, 9, 12, 18, 19, 22, 17],
    "height_inches": [7, 8, 9, 11, 13, 14, 15, 12],
    "species": ["Dog"] * 4 + ["Cat"] * 4,
    "barks": [1] * 4 + [0] * 4,
})
more_pets = pd.concat([pets, extra], ignore_index=True)
test_ten_models("New clue + new pets  ", more_pets)
