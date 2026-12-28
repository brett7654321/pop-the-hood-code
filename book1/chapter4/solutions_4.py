from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from race_forest import X, y

total = 0
for seed in range(10):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=seed
    )
    model = LogisticRegression(max_iter=5000)
    model.fit(X_train, y_train)
    total += model.score(X_test, y_test)
print(f"Logistic regression: {total / 10 * 100:.0f}%")
