import random

import pandas as pd

random.seed(4)
rows = []
for _ in range(985):   # normal life
    rows.append([round(random.lognormvariate(3.5, 0.7), 2),
                 min(23, max(6, round(random.gauss(15, 3.5)))),
                 round(random.expovariate(1 / 6), 1), 0])
for _ in range(15):    # a thief with a stolen card number
    rows.append([round(random.uniform(150, 1500), 2),
                 random.choice([0, 1, 2, 3, 4, 5, 23]),
                 round(random.uniform(100, 2000), 1), 1])
random.shuffle(rows)

charges = pd.DataFrame(rows, columns=[
    "dollars", "hour", "miles_from_home", "fraud",
])
# The answers go in a separate file. No peeking!
charges[["fraud"]].to_csv("answers.csv", index=False)
charges.drop(columns="fraud").to_csv("charges.csv", index=False)
print("Saved", len(charges), "charges")
