import random

import pandas as pd

random.seed(9)
# THE SECRET RECIPE: three kinds of customer
KINDS = [
    (110, 4, 1.2, 90, 25),     # visits, spread, dollars, spread
    (60, 14, 3.0, 70, 20),
    (40, 2.5, 0.8, 900, 180),
]
rows = []
for count, visits, v_spread, dollars, d_spread in KINDS:
    for _ in range(count):
        rows.append([
            max(1, round(random.gauss(visits, v_spread))),
            max(20, round(random.gauss(dollars, d_spread))),
        ])
random.shuffle(rows)   # hide which kind is which
customers = pd.DataFrame(rows, columns=[
    "visits_per_year", "dollars_per_visit",
])
customers.to_csv("customers.csv", index=False)
print("Saved", len(customers), "customers to customers.csv")
