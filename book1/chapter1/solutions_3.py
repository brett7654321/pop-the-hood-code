import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from first_ai import df

rabbits = pd.DataFrame({
    "weight_lbs": [3, 4, 5, 4, 3, 5],
    "height_inches": [6, 7, 7, 6, 5, 6],
    "species": ["Rabbit"] * 6,
})
all_pets = pd.concat([df, rabbits], ignore_index=True)

clues = ["weight_lbs", "height_inches"]
model = DecisionTreeClassifier(random_state=42)
model.fit(all_pets[clues], all_pets["species"])

mystery = pd.DataFrame({
    "weight_lbs": [4, 9, 60],
    "height_inches": [6, 9, 25],
})
print()
print(model.predict(mystery))
