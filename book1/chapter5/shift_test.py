import numpy as np
from sklearn.neighbors import KNeighborsClassifier

from read_digits import X_test, X_train, model, y_test, y_train

def shift(X, pixels):
    """Slide every digit to the right, filling with blank."""
    images = X.reshape(-1, 8, 8)
    moved = np.zeros_like(images)
    if pixels > 0:
        moved[:, :, pixels:] = images[:, :, :-pixels]
    elif pixels < 0:
        moved[:, :, :pixels] = images[:, :, -pixels:]
    else:
        moved = images
    return moved.reshape(-1, 64)

print("Before the fix:")
for pixels in [0, 1, 2]:
    score = model.score(shift(X_test, pixels), y_test)
    print(f"  moved {pixels} pixels: {score * 100:.0f}%")

# THE FIX: study copies that have been moved around, too
moves = [-2, -1, 0, 1, 2]
bigger_X = np.vstack([shift(X_train, m) for m in moves])
bigger_y = np.tile(y_train, len(moves))
tougher = KNeighborsClassifier(n_neighbors=3)
tougher.fit(bigger_X, bigger_y)

print("After the fix:")
for pixels in [0, 1, 2]:
    score = tougher.score(shift(X_test, pixels), y_test)
    print(f"  moved {pixels} pixels: {score * 100:.0f}%")
