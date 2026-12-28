from sklearn.neighbors import KNeighborsClassifier

from digits_net import X_test, X_train, y_test, y_train

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
print(f"Nearest neighbors: {model.score(X_test, y_test):.1%}")
