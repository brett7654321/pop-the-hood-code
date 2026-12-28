import matplotlib.pyplot as plt
import numpy as np

from palette import colors, groups, photo

# Repaint every pixel with its group's color
repainted = colors[groups].reshape(photo.shape)
order = np.bincount(groups).argsort()[::-1]

fig, axes = plt.subplots(1, 3, figsize=(11, 3),
                         width_ratios=[4, 4, 1])
axes[0].imshow(photo)
axes[0].set_title("The photo")
axes[1].imshow(repainted)
axes[1].set_title("Only 5 colors")
axes[2].imshow(colors[order].reshape(5, 1, 3))
axes[2].set_title("Palette")
for box in axes:
    box.axis("off")
plt.tight_layout()
plt.savefig("palette.png", dpi=200)
plt.show()
