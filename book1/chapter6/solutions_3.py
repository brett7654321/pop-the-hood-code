from sklearn.datasets import make_classification
from sklearn.model_selection import (
    cross_val_score,
    train_test_split,
)
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(
    n_samples=600, n_features=12, n_informative=5,
    flip_y=0.20, random_state=3
)
# Lock the exam away before tuning anything
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=3
)

best_depth, best_score = None, 0
for depth in [2, 3, 4, 5, 6, 8, 12]:
    tree = DecisionTreeClassifier(
        max_depth=depth, random_state=0
    )
    score = cross_val_score(tree, X_train, y_train, cv=5).mean()
    print(f"Depth {depth:2}: {score:.0%}")
    if score > best_score:
        best_depth, best_score = depth, score

print("Best depth:", best_depth)
for name, depth in [("Broken", None), ("Fixed", best_depth)]:
    tree = DecisionTreeClassifier(
        max_depth=depth, random_state=0
    )
    tree.fit(X_train, y_train)
    print(f"{name:6} studied {tree.score(X_train, y_train):.0%}"
          f", exam {tree.score(X_test, y_test):.0%}")
