import random

import pandas as pd

random.seed(3)
BUSY = {"Mon": 900, "Tue": 950, "Wed": 940, "Thu": 920,
        "Fri": 800, "Sat": 300, "Sun": 250}
rows = []
for week in range(1, 13):
    for day, usual in BUSY.items():
        rows.append([week, day,
                     round(usual * random.gauss(1, 0.06))])
visits = pd.DataFrame(rows, columns=["week", "day", "visits"])
# Two strange days
visits.loc[(visits.week == 5) & (visits.day == "Sun"),
           "visits"] = 880
visits.loc[(visits.week == 9) & (visits.day == "Tue"),
           "visits"] = 310

def odd_days(values, middle, spread):
    return visits[(values - middle).abs() / spread > 3]

everything = visits["visits"]
print("Compared to all days:",
      len(odd_days(everything, everything.mean(),
                   everything.std())), "odd")

# Compare each day to the usual for that day of the week
usual = visits.groupby("day")["visits"].transform("median")
gap = visits["visits"] / usual     # 1.0 means a usual day
odd = visits[(gap < 0.7) | (gap > 1.3)]
print("Compared to the same weekday:")
print(odd.to_string(index=False))
