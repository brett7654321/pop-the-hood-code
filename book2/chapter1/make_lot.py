import random

import pandas as pd

random.seed(12)
rows = []
for number in range(1, 301):
    age = random.randint(1, 25)
    miles = round(age * random.uniform(3000, 16000))
    horsepower = random.randrange(100, 501, 5)
    rows.append([number, age, miles, horsepower])

lot = pd.DataFrame(rows, columns=[
    "car", "age_years", "miles", "horsepower",
])
lot.to_csv("lot.csv", index=False)
print("Saved", len(lot), "cars to lot.csv")
