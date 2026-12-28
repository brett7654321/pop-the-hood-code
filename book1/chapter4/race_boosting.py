from sklearn.ensemble import GradientBoostingClassifier

from race_forest import X_test, X_train, y_test, y_train

boosting = GradientBoostingClassifier(
    n_estimators=100, learning_rate=0.1, random_state=0
)
boosting.fit(X_train, y_train)

# Check the team's answers as each new tree joins
stages = list(boosting.staged_predict(X_test))
for count in [1, 5, 20, 50, 100]:
    score = (stages[count - 1] == y_test).mean()
    print(f"Trees on the team: {count:3}  "
          f"Score: {score * 100:.0f}%")
