import random

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from animal_tree import X, y

# Add a clue that means nothing at all
random.seed(0)
X = X.copy()
X["lucky"] = [random.random() for _ in range(len(X))]

forest = RandomForestClassifier(random_state=0)
forest.fit(X, y)
shares = pd.Series(forest.feature_importances_, index=X.columns)
shares = shares.sort_values(ascending=False) * 100
print(shares.round(1).to_string())

# The better test: leave a clue out and see what happens
def average_score(clues):
    total = 0
    for seed in range(10):
        X_train, X_test, y_train, y_test = train_test_split(
            X[clues], y, test_size=0.25, random_state=seed
        )
        forest.fit(X_train, y_train)
        total += forest.score(X_test, y_test)
    return total / 10 * 100

everything = list(X.columns)
print()
print(f"All clues:        {average_score(everything):.1f}%")
for clue in ["lucky", "feathers"]:
    rest = [c for c in everything if c != clue]
    print(f"Without {clue + ':':9} {average_score(rest):.1f}%")
