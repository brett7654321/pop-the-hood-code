import random

import pandas as pd

random.seed(11)
rows = []
for _ in range(1500):
    race = []
    times = []
    for car in range(2):
        horsepower = random.randint(200, 700)
        pounds = random.randint(2400, 4500)
        grip = random.randint(1, 10)       # tires: 10 is best
        reaction = random.uniform(0.1, 0.8)
        race += [horsepower, pounds, grip, round(reaction, 2)]

        # THE SECRET RECIPE for the finish time
        seconds = 5.825 * (pounds / horsepower) ** (1 / 3)
        seconds += reaction
        if horsepower > 60 * grip:   # too much power, tires spin
            seconds += 1.5
        times.append(seconds + random.gauss(0, 0.15))
    rows.append(race + ["me" if times[0] < times[1] else "them"])

columns = ["my_hp", "my_pounds", "my_grip", "my_reaction",
           "their_hp", "their_pounds", "their_grip",
           "their_reaction", "winner"]
pd.DataFrame(rows, columns=columns).to_csv(
    "races.csv", index=False
)
print("Saved", len(rows), "races to races.csv")
