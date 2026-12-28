import matplotlib.pyplot as plt

from signs import SHAPES, make_signs

X, y = make_signs(count=8, seed=1)
fig, axes = plt.subplots(1, 8, figsize=(12, 1.9))
for box, picture, answer in zip(axes, X, y):
    box.imshow(picture[:, :, 0], cmap="gray", vmin=0, vmax=255)
    box.set_title(SHAPES[answer])
    box.axis("off")
plt.tight_layout()
plt.savefig("signs.png", dpi=200)
plt.show()
