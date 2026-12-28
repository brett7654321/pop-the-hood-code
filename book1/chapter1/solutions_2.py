from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from racer_or_daily import df

print()
for seed in [1, 2, 3, 4, 5]:
    X_train, X_test, y_train, y_test = train_test_split(
        df[["horsepower"]], df["kind"],
        test_size=0.25, random_state=seed
    )
    model = DecisionTreeClassifier(random_state=0)
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test) * 100
    print(f"Shuffle {seed}: {score:.0f}%")
