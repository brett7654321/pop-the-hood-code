import pandas as pd
from sklearn.linear_model import LinearRegression

# 1. THE FLASHCARDS (speed -> feet needed to stop)
df = pd.DataFrame({
    "speed_mph": [10, 20, 30, 40, 50, 60, 70],
    "stop_feet": [15, 42, 78, 125, 175, 240, 310],
})
X = df[["speed_mph"]]  # double brackets: a table
y = df["stop_feet"]    # single brackets: a column

# 2. CREATE AND TRAIN
model = LinearRegression()
model.fit(X, y)

# 3. READ THE TWO DIALS
print(f"Slope:     {model.coef_[0]:.2f} feet per mph")
print(f"Intercept: {model.intercept_:.2f} feet")

# 4. PREDICT NEW SPEEDS
new_speeds = pd.DataFrame({"speed_mph": [35, 55]})
for speed, feet in zip(new_speeds["speed_mph"],
                       model.predict(new_speeds)):
    print(f"At {speed} mph: about {feet:.0f} feet to stop")
