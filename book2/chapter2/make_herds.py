import math
import random

import pandas as pd

random.seed(6)
rows = []
# Herd 1 follows a bend in the river
for _ in range(120):
    angle = random.uniform(0, math.pi)
    rows.append([10 + 7 * math.cos(angle) + random.gauss(0, 0.4),
                 6 + 7 * math.sin(angle) + random.gauss(0, 0.4)])
# Herd 2 stays in a meadow, inside the bend
for _ in range(60):
    rows.append([10 + random.gauss(0, 0.9),
                 6 + random.gauss(0, 0.9)])
# Five collars glitch and report nonsense
rows += [[1.0, 17.5], [19.5, 16.5], [2.5, 1.0],
         [18.5, 1.5], [14.0, 2.0]]

pings = pd.DataFrame(rows, columns=["miles_east", "miles_north"])
pings = pings.sample(frac=1, random_state=0).round(2)
pings.to_csv("pings.csv", index=False)
print("Saved", len(pings), "pings to pings.csv")
