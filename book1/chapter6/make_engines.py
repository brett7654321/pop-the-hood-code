import math
import random

import pandas as pd

random.seed(21)
rows = []
for _ in range(3000):
    miles = random.randint(5, 250)        # in thousands
    oil_age = random.randint(0, 20)       # thousands of miles
    temp = random.gauss(200, 12)          # degrees F
    shake = random.uniform(0, 10)         # vibration

    # THE SECRET RECIPE for the chance of failure
    score = (0.015 * miles + 0.20 * oil_age
             + 0.08 * (temp - 200) + 0.45 * shake - 9.5)
    failed = int(random.random() < 1 / (1 + math.exp(-score)))

    # What the shop charged AFTERWARD
    bill = random.randint(2000, 6000) if failed else 0
    rows.append([miles, oil_age, round(temp), round(shake, 1),
                 bill, failed])

columns = ["thousand_miles", "oil_age", "temp_f",
           "shake", "repair_bill", "failed"]
engines = pd.DataFrame(rows, columns=columns)
engines.to_csv("engines.csv", index=False)
print("Engines:", len(engines))
print("Failed: ", engines["failed"].sum())
