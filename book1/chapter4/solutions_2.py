from sklearn.ensemble import RandomForestClassifier

from race_forest import X_test, X_train, y_test, y_train

for count in [1, 5, 20, 100, 300]:
    forest = RandomForestClassifier(
        n_estimators=count, random_state=0
    )
    forest.fit(X_train, y_train)
    score = forest.score(X_test, y_test)
    print(f"{count:3} trees: {score * 100:.0f}%")
