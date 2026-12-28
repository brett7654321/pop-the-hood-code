import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_sample_image

photo = load_sample_image("china.jpg")
print("Photo:", photo.shape)
pixels = photo.reshape(-1, 3)     # one row per pixel
print("Pixels:", pixels.shape)

# 5,000 random pixels are plenty to find the main colors
picker = np.random.default_rng(0)
some = pixels[picker.choice(len(pixels), 5000, replace=False)]

model = KMeans(n_clusters=5, n_init=10, random_state=0)
model.fit(some)
groups = model.predict(pixels)    # now sort every pixel
colors = model.cluster_centers_.round().astype(int)

if __name__ == "__main__":
    for group in np.bincount(groups).argsort()[::-1]:
        red, green, blue = colors[group]
        share = (groups == group).mean()
        print(f"#{red:02x}{green:02x}{blue:02x}"
              f"  red {red:3}, green {green:3}, blue {blue:3}"
              f"  {share:4.0%}")
