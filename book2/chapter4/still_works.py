from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

from squeeze_digits import X, digits

X_train, X_test, y_train, y_test = train_test_split(
    X, digits.target, test_size=0.2, random_state=42
)
for pieces in [2, 5, 10, 20, 64]:
    pca = PCA(n_components=pieces, random_state=0)
    small_train = pca.fit_transform(X_train)
    small_test = pca.transform(X_test)   # no peeking
    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(small_train, y_train)
    score = model.score(small_test, y_test)
    print(f"{pieces:2} numbers per digit: {score:.0%}")
