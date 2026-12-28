import matplotlib.pyplot as plt
from sklearn.datasets import load_sample_image

from slide_filter import edge_filter, slide

photo = load_sample_image("china.jpg")
print("Color photo:", photo.shape)
gray = photo.mean(axis=2)           # average the three colors
print("Gray photo: ", gray.shape)
edges = abs(slide(gray, edge_filter))

fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
axes[0].imshow(gray, cmap="gray")
axes[0].set_title("What we see")
axes[1].imshow(edges, cmap="gray_r", vmax=300)
axes[1].set_title("What the filter reports")
for box in axes:
    box.axis("off")
plt.tight_layout()
plt.savefig("edges.png", dpi=200)
plt.show()
