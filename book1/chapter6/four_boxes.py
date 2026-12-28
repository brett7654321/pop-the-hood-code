from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
)

# 1 = failing, 0 = fine
actual  = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
guessed = [1, 1, 1, 0, 1, 0, 0, 0, 0, 0]

print(confusion_matrix(actual, guessed))
print("Precision:", precision_score(actual, guessed))
print("Recall:   ", recall_score(actual, guessed))
