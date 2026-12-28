import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from animal_tree import X_train, clues, y_train

forest = RandomForestClassifier(random_state=0)
forest.fit(X_train, y_train)

mystery = pd.DataFrame([
    [0, 0, 0, 0, 1, 300],  # swims, warm-blooded, 300 pounds
    [0, 1, 1, 0, 0, 0.1],  # feathers, eggs, very tiny
    [1, 1, 1, 1, 1, 50],   # a bit of everything
], columns=clues)

print("Order:", list(forest.classes_))
for votes in forest.predict_proba(mystery):
    print([f"{share * 100:.0f}%" for share in votes])
