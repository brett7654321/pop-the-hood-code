from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# 1. LOAD 1,797 REAL HANDWRITTEN DIGITS (8 x 8 pixels each)
digits = load_digits()
X = digits.data     # already flattened: 64 numbers per digit
y = digits.target   # what the person meant to write

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 2. CREATE AND TRAIN (ask the 3 closest matches)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

if __name__ == "__main__":
    print("Digits:", len(X), " Pixels each:", X.shape[1])
    print("One digit as numbers:")
    print(digits.images[0].astype(int))

    score = model.score(X_test, y_test)
    wrong = (model.predict(X_test) != y_test).sum()
    print(f"\nScore: {score * 100:.1f}%")
    print(f"Missed {wrong} of {len(X_test)}")
