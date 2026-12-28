import pandas as pd
from sklearn.ensemble import (
    GradientBoostingClassifier,
    RandomForestClassifier,
)
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

animals = pd.read_csv("animals.csv")
races = pd.read_csv("races.csv")
jobs = {
    "Animals": (animals.drop(columns=["animal", "group"]),
                animals["group"]),
    "Races": (races.drop(columns="winner"), races["winner"]),
}
models = {
    "One tree": DecisionTreeClassifier(random_state=0),
    "Forest": RandomForestClassifier(random_state=0),
    "Boosting": GradientBoostingClassifier(random_state=0),
}

for job, (X, y) in jobs.items():
    print(job)
    for name, model in models.items():
        total = 0
        for seed in range(10):  # 10 different shuffles
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.25, random_state=seed
            )
            model.fit(X_train, y_train)
            total += model.score(X_test, y_test)
        print(f"  {name:9} {total / 10 * 100:.0f}%")
