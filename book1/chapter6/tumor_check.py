from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_predict,
)

data = load_breast_cancer()
X = data.data
y = (data.target == 0).astype(int)  # 1 = cancer, 0 = harmless
print(f"Patients: {len(y)}, with cancer: {y.sum()}")

# Every patient gets a turn on the exam (5 folds)
forest = RandomForestClassifier(random_state=0)
folds = StratifiedKFold(5, shuffle=True, random_state=0)
risks = cross_val_predict(
    forest, X, y, cv=folds, method="predict_proba"
)[:, 1]

for cutoff in [0.5, 0.3, 0.1]:
    _, false_alarm, missed, caught = confusion_matrix(
        y, risks >= cutoff).ravel()
    print(f"Flag at {cutoff:.0%}: missed {missed:2}, "
          f"false alarms {false_alarm:2}, "
          f"recall {caught / (caught + missed):.0%}")
