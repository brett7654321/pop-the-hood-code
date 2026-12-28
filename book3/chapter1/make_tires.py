import random

import pandas as pd

random.seed(5)
rows = []
for _ in range(1000):
    temp = random.uniform(120, 260)       # degrees F
    pressure = random.uniform(24, 40)     # psi
    # THE SECRET RECIPE: grip is good near 190 F and 32 psi
    off = ((temp - 190) / 52) ** 2 + ((pressure - 32) / 6) ** 2
    grip = off + random.gauss(0, 0.08) < 1
    rows.append([round(temp), round(pressure, 1), int(grip)])
tires = pd.DataFrame(rows, columns=["temp_f", "psi", "grip"])
tires.to_csv("tires.csv", index=False)
print("Saved", len(tires), "laps to tires.csv")
print("Good grip:", tires["grip"].sum())
