from sklearn.metrics import mean_absolute_error

actual = [13.0, 12.0, 15.0, 10.0]
guessed = [12.5, 13.0, 14.5, 12.0]

total = 0
for a, g in zip(actual, guessed):
    total += abs(a - g)

print("By hand:     ", total / len(actual))
print("scikit-learn:", mean_absolute_error(actual, guessed))
