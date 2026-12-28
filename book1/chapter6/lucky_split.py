from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

digits = load_digits()
X, y = digits.data, digits.target
tree = DecisionTreeClassifier(random_state=0)

scores = []
for seed in range(20):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.1, random_state=seed
    )
    tree.fit(X_train, y_train)
    scores.append(tree.score(X_test, y_test))
print(f"Worst shuffle: {min(scores):.0%}")
print(f"Best shuffle:  {max(scores):.0%}")
