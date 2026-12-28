from sklearn.neighbors import KNeighborsClassifier

from read_digits import X_test, X_train, y_test, y_train

for k in [1, 3, 7, 15, 25, 100, 500]:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)
    print(f"K = {k:3}: {score * 100:.1f}%")
