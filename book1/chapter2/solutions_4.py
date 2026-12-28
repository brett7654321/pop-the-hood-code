import pandas as pd
from sklearn.linear_model import LinearRegression

runs = pd.DataFrame({
    "horsepower": [150, 200, 250, 300, 350,
                   400, 450, 500, 600, 700],
    "weight_lbs": [2900, 3300, 2500, 4500, 3600,
                   5400, 3400, 4200, 3500, 3800],
    "seconds": [15.6, 14.8, 12.5, 14.4, 12.7,
                13.9, 11.4, 11.8, 10.5, 10.2],
})
runs["pounds_per_hp"] = (
    runs["weight_lbs"] / runs["horsepower"]
)

for clue in ["horsepower", "pounds_per_hp"]:
    total = 0
    for i in runs.index:
        study = runs.drop(index=i)  # every run but one
        exam = runs.loc[[i]]        # the one left out
        model = LinearRegression()
        model.fit(study[[clue]], study["seconds"])
        guess = model.predict(exam[[clue]])[0]
        total += abs(guess - runs.loc[i, "seconds"])
    print(f"{clue:14} off by {total / len(runs):.2f} seconds")
