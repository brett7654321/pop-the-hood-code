import random

import pandas as pd

random.seed(7)
rows = []
for _ in range(200):
    age = random.randint(1, 15)
    miles = age * random.randint(6, 18)  # in thousands
    horsepower = random.randrange(120, 451, 10)

    # THE SECRET RECIPE for the price
    price = 20000 - 900 * age - 50 * miles + 60 * horsepower
    price += random.gauss(0, 1500)  # haggling, dents, luck

    rows.append([age, miles, horsepower, round(price)])

cars = pd.DataFrame(rows, columns=[
    "age_years", "thousand_miles", "horsepower", "price",
])
cars.to_csv("used_cars.csv", index=False)
print("Saved", len(cars), "cars to used_cars.csv")
