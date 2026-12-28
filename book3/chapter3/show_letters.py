import matplotlib.pyplot as plt

from letters import ALPHABET, order, sideways, X, y

fig, axes = plt.subplots(2, 12, figsize=(12, 2.4))
for column, row in enumerate(order[:12]):
    for box, picture in zip(axes[:, column],
                            [sideways[row], X[row]]):
        box.imshow(picture[:, :, 0], cmap="gray_r")
        box.axis("off")
    axes[0, column].set_title(ALPHABET[y[row]])
plt.tight_layout()
plt.savefig("letters.png", dpi=200)
plt.show()
