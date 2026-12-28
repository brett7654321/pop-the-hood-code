import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

from palette import photo, pixels, some

fig, axes = plt.subplots(1, 4, figsize=(12, 2.6))
for box, k in zip(axes, [2, 4, 8, 16]):
    model = KMeans(n_clusters=k, n_init=10, random_state=0)
    model.fit(some)
    colors = model.cluster_centers_.round().astype(int)
    repainted = colors[model.predict(pixels)]
    miss = abs(repainted - pixels.astype(int)).mean()
    print(f"{k:2} colors: off by {miss:.0f} per number")
    box.imshow(repainted.reshape(photo.shape))
    box.set_title(f"{k} colors")
    box.axis("off")
plt.tight_layout()
plt.savefig("poster.png", dpi=200)
plt.show()
