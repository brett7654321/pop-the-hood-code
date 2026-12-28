import matplotlib.pyplot as plt

from clothes import NAMES, X_train, y_train

fig, axes = plt.subplots(1, 10, figsize=(12, 1.8))
for number, box in enumerate(axes):
    picture = X_train[y_train == number][0]
    box.imshow(picture[:, :, 0], cmap="gray_r")
    box.set_title(NAMES[number], fontsize=10)
    box.axis("off")
plt.tight_layout()
plt.savefig("clothes.png", dpi=200)
plt.show()
