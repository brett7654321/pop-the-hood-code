import matplotlib.pyplot as plt

from squeeze_digits import X, squeeze

steps = [2, 5, 10, 20, 40]
fig, axes = plt.subplots(4, 6, figsize=(8, 5.6))
for row, digit in enumerate([0, 3, 5, 7]):
    versions = [("Original", X[digit])]
    for pieces in steps:
        _, _, rebuilt = squeeze(pieces)
        versions.append((f"{pieces} pieces", rebuilt[digit]))
    for box, (title, picture) in zip(axes[row], versions):
        box.imshow(picture.reshape(8, 8), cmap="gray_r",
                   vmin=0, vmax=16)
        box.axis("off")
        if row == 0:
            box.set_title(title, fontsize=10)
plt.tight_layout()
plt.savefig("rebuilt.png", dpi=200)
plt.show()
