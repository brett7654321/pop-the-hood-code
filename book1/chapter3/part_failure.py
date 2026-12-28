import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# 1. LOAD THE FLASHCARDS (1 = failed, 0 = still fine)
parts = pd.read_csv("parts.csv")
clues = ["thousand_miles", "temp_f"]
X = parts[clues]
y = parts["failed"]

# 2. THE GOLDEN RULE
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# 3. CREATE AND TRAIN
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 4. GRADE IT, AND COMPARE TO A LAZY GUESS
accuracy = model.score(X_test, y_test)
lazy = (y_test == 0).mean()  # always say "still fine"
print(f"Model accuracy:  {accuracy * 100:.0f}%")
print(f"Lazy guesser:    {lazy * 100:.0f}%")

# 5. HOW SURE IS IT?
garage = pd.DataFrame({
    "thousand_miles": [30, 95, 180],
    "temp_f": [195, 212, 230],
})
answers = model.predict(garage)
chances = model.predict_proba(garage)

print()
for i in range(len(garage)):
    miles = garage.loc[i, "thousand_miles"]
    risk = chances[i][1] * 100  # column 1 = "failed"
    print(f"{miles:3},000 miles: answer {answers[i]}, "
          f"failure risk {risk:.0f}%")
