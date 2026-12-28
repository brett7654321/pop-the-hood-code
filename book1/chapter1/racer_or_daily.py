import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

# 1. THE FLASHCARDS (12 daily drivers, then 12 racers)
car_data = {
    "horsepower": [130, 158, 180, 203, 250, 290,
                   310, 355, 400, 420, 450, 375,
                   240, 260, 300, 320, 340, 380,
                   410, 450, 500, 550, 620, 700],
    "weight_lbs": [2600, 2900, 3200, 3400, 3700, 4200,
                   4500, 4900, 5400, 5700, 6000, 5200,
                   1900, 2100, 2400, 2500, 2700, 2800,
                   2900, 3100, 3200, 3300, 3400, 3500],
    "kind": ["Daily"] * 12 + ["Racer"] * 12,
}
df = pd.DataFrame(car_data)

# 2. BUILD A BETTER CLUE: horsepower per 1,000 pounds
df["power_to_weight"] = (
    df["horsepower"] / df["weight_lbs"] * 1000
)

# 3. TEST EACH SET OF CLUES ON 20 DIFFERENT SPLITS
def average_score(clues):
    total = 0
    for seed in range(20):
        X_train, X_test, y_train, y_test = train_test_split(
            df[clues], df["kind"],
            test_size=0.25, random_state=seed
        )
        model = DecisionTreeClassifier(random_state=0)
        model.fit(X_train, y_train)
        total += model.score(X_test, y_test)
    return total / 20 * 100

hp_score = average_score(["horsepower"])
ratio_score = average_score(["power_to_weight"])
print(f"Horsepower only: {hp_score:.0f}%")
print(f"Power-to-weight: {ratio_score:.0f}%")

# 4. POP THE HOOD ON THE WINNER
clues = ["power_to_weight"]
model = DecisionTreeClassifier(random_state=0)
model.fit(df[clues], df["kind"])
print()
print(export_text(model, feature_names=clues))
