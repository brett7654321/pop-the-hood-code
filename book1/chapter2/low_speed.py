import pandas as pd
from sklearn.linear_model import LinearRegression

from stopping_distance import df, model

slow = pd.DataFrame({"speed_mph": [5, 10, 55]})
print()
print("Straight line:")
for speed, feet in zip(slow["speed_mph"], model.predict(slow)):
    print(f"  {speed} mph -> {feet:.0f} feet")

# Give the model a second clue: speed times speed
df["speed_squared"] = df["speed_mph"] ** 2
slow["speed_squared"] = slow["speed_mph"] ** 2
clues = ["speed_mph", "speed_squared"]

curve = LinearRegression()
curve.fit(df[clues], df["stop_feet"])
print("With speed squared:")
for speed, feet in zip(slow["speed_mph"],
                       curve.predict(slow[clues])):
    print(f"  {speed} mph -> {feet:.0f} feet")
