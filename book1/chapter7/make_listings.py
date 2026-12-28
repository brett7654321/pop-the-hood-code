import math
import random

import pandas as pd

random.seed(8)
rows = []
for number in range(1, 2501):
    age = random.randint(1, 15)
    miles = age * random.randint(6, 18)  # in thousands
    power = random.randrange(120, 451, 10)
    owners = min(random.randint(1, 5), age)
    accident = random.random() < 0.25

    # THE SECRET RECIPE for a lemon
    score = (0.012 * miles + 0.35 * owners
             + 1.3 * accident - 4.2)
    lemon = random.random() < 1 / (1 + math.exp(-score))

    # Sellers of lemons often drop the price to be rid of them
    price = 20000 - 900 * age - 50 * miles + 60 * power
    price += random.gauss(0, 1200)
    if lemon:
        price -= random.uniform(500, 6000)
    price = max(price, 500)

    # Filled in LATER, after somebody bought the car
    repairs = random.randint(2, 6) if lemon else (
        random.randint(0, 1))

    # Real files are messy
    if random.random() < 0.02:
        miles = miles * 1000      # typed 85000 instead of 85
    if random.random() < 0.05:
        miles = None              # left blank
    rows.append([number, age, miles, power, owners,
                 "yes" if accident else "no",
                 f"${price:,.0f}", repairs, int(lemon)])

rows += random.sample(rows, 40)   # listed twice by accident
listings = pd.DataFrame(rows, columns=[
    "listing", "age_years", "thousand_miles", "horsepower",
    "owners", "accident", "price", "repairs_after_sale",
    "lemon",
])
listings.to_csv("listings.csv", index=False)
print("Saved", len(listings), "listings to listings.csv")
