import matplotlib.pyplot as plt

from read_digits import X_test, X_train, model, y_test, y_train

guesses = model.predict(X_test)
missed = (guesses != y_test).nonzero()[0]
rows = [0, missed[0], missed[1]]  # one hit, two misses

fig, axes = plt.subplots(3, 4, figsize=(7, 6))
for row, i in zip(axes, rows):
    row[0].imshow(X_test[i].reshape(8, 8), cmap="gray_r")
    row[0].set_title(f"Meant {y_test[i]}, read {guesses[i]}",
                     fontsize=10)

    # Which 3 training digits were closest?
    _, closest = model.kneighbors([X_test[i]])
    for box, j in zip(row[1:], closest[0]):
        box.imshow(X_train[j].reshape(8, 8), cmap="gray_r")
        box.set_title(f"Neighbor: {y_train[j]}", fontsize=10)

for box in axes.flat:
    box.axis("off")
plt.tight_layout()
plt.savefig("neighbors.png", dpi=200)
plt.show()
