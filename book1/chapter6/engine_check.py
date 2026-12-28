import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split

engines = pd.read_csv("engines.csv")
clues = ["thousand_miles", "oil_age", "temp_f", "shake"]
X = engines[clues]
y = engines["failed"]

# stratify=y keeps the same share of failures in both piles
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)

def report(guesses):
    fine, false_alarm, missed, caught = confusion_matrix(
        y_test, guesses).ravel()
    print(f"  Caught {caught}, missed {missed}, "
          f"false alarms {false_alarm}")
    print(f"  Precision {precision_score(y_test, guesses):.0%}"
          f", recall {recall_score(y_test, guesses):.0%}")

if __name__ == "__main__":
    print(f"Lazy mechanic: {(y_test == 0).mean():.1%} accuracy")
    print(f"Our model:     {model.score(X_test, y_test):.1%}")
    report(model.predict(X_test))
