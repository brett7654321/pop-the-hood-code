import math
import random

import pandas as pd

random.seed(3)
rows = []
for _ in range(400):
    miles = random.randint(5, 200)     # in thousands
    temp = random.randint(180, 240)    # degrees F

    # THE SECRET RECIPE: hot, high-mileage parts are riskier
    score = 0.05 * miles + 0.10 * (temp - 210) - 5
    chance = 1 / (1 + math.exp(-score))
    failed = 1 if random.random() < chance else 0

    rows.append([miles, temp, failed])

parts = pd.DataFrame(rows, columns=[
    "thousand_miles", "temp_f", "failed",
])
parts.to_csv("parts.csv", index=False)
print("Saved", len(parts), "water pumps to parts.csv")
print("Failed:", parts["failed"].sum())
