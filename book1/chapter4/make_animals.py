import random

import pandas as pd

# name: (fur, feathers, eggs, cold-blooded, swims, pounds, group)
SPECIES = {
    "dog":       (1, 0, 0, 0, 0, 45, "Mammal"),
    "bear":      (1, 0, 0, 0, 0, 400, "Mammal"),
    "bat":       (1, 0, 0, 0, 0, 0.5, "Mammal"),
    "dolphin":   (0, 0, 0, 0, 1, 350, "Mammal"),
    "platypus":  (1, 0, 1, 0, 1, 4, "Mammal"),
    "eagle":     (0, 1, 1, 0, 0, 10, "Bird"),
    "penguin":   (0, 1, 1, 0, 1, 30, "Bird"),
    "ostrich":   (0, 1, 1, 0, 0, 250, "Bird"),
    "duck":      (0, 1, 1, 0, 1, 3, "Bird"),
    "owl":       (0, 1, 1, 0, 0, 4, "Bird"),
    "snake":     (0, 0, 1, 1, 0, 5, "Reptile"),
    "turtle":    (0, 0, 1, 1, 1, 15, "Reptile"),
    "alligator": (0, 0, 1, 1, 1, 500, "Reptile"),
    "gecko":     (0, 0, 1, 1, 0, 0.2, "Reptile"),
    "iguana":    (0, 0, 1, 1, 0, 9, "Reptile"),
}
random.seed(5)
rows = []
for _ in range(600):
    name = random.choice(list(SPECIES))
    *facts, pounds, group = SPECIES[name]
    # Tired volunteers write down a wrong fact 15% of the time
    facts = [1 - f if random.random() < 0.15 else f
             for f in facts]
    pounds = round(pounds * random.uniform(0.6, 1.4), 1)
    rows.append([name, *facts, pounds, group])

columns = ["animal", "fur", "feathers", "eggs",
           "cold_blooded", "swims", "pounds", "group"]
pd.DataFrame(rows, columns=columns).to_csv(
    "animals.csv", index=False
)
print("Saved", len(rows), "sightings to animals.csv")
