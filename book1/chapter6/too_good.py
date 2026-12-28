from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

from engine_check import clues, engines, y

tree = DecisionTreeClassifier(max_depth=4, random_state=0)
for name, columns in [
    ("With repair_bill", clues + ["repair_bill"]),
    ("Without it", clues),
]:
    scores = cross_val_score(
        tree, engines[columns], y, cv=5, scoring="recall"
    )
    print(f"{name:17} catches {scores.mean():.0%} of failures")
