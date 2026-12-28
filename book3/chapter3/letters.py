from string import ascii_uppercase as ALPHABET

import numpy as np
from sklearn.datasets import fetch_openml

# This downloads about 250 MB the first time you run it.
# After that, it uses the copy on your computer.
data = fetch_openml(data_id=41039, as_frame=False)
answers = data.target.astype(int)

# 0-9 are digits, 10-35 are A to Z, and we skip the rest
keep = (answers >= 10) & (answers < 36)
sideways = data.data[keep].reshape(-1, 28, 28, 1)
X = sideways.swapaxes(1, 2).astype("float32")   # stand them up
y = answers[keep] - 10                          # A = 0, Z = 25

# Shuffle, then lock away 5,000 letters for the exam
order = np.random.default_rng(0).permutation(len(X))
X_train, y_train = X[order[:20000]], y[order[:20000]]
X_test, y_test = X[order[-5000:]], y[order[-5000:]]

if __name__ == "__main__":
    print(f"{len(X):,} letters, each {X[0].shape}")
    print("Kinds of letter:", len(set(y)))
