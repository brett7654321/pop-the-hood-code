import random

import pandas as pd

random.seed(2)
rows = []
for _ in range(500):   # a healthy battery bank
    amps = random.uniform(0, 60)
    # Pulling more current makes the voltage sag a bit
    volts = 26 - 0.05 * amps + random.gauss(0, 0.1)
    temp = 70 + 0.15 * amps + random.gauss(0, 1.5)
    rows.append([round(amps, 1), round(volts, 2),
                 round(temp, 1)])
healthy = pd.DataFrame(rows, columns=["amps", "volts", "temp_f"])
healthy.to_csv("healthy.csv", index=False)
print("Saved", len(healthy), "healthy readings to healthy.csv")
