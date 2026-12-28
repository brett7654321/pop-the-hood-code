from sklearn.tree import DecisionTreeClassifier

from animal_tree import X_test, X_train, y_test, y_train

print("Depth  Leaves  Studied  Exam")
for depth in [1, 2, 3, 5, 10, None]:
    tree = DecisionTreeClassifier(
        max_depth=depth, random_state=0
    )
    tree.fit(X_train, y_train)
    studied = tree.score(X_train, y_train) * 100
    exam = tree.score(X_test, y_test) * 100
    print(f"{str(depth):5} {tree.get_n_leaves():6}"
          f" {studied:7.0f}% {exam:4.0f}%")
