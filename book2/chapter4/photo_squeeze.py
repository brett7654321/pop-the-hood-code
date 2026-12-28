import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_sample_image
from sklearn.decomposition import PCA

photo = load_sample_image("china.jpg")[:424]  # 424 x 640
TILE = 8

# Cut the photo into 8 x 8 tiles. Each tile is one row.
down, across = 424 // TILE, 640 // TILE
tiles = (photo.reshape(down, TILE, across, TILE, 3)
         .swapaxes(1, 2)
         .reshape(down * across, TILE * TILE * 3))

def rebuild(rows):
    """Lay the tiles back in place to make a photo."""
    picture = (rows.reshape(down, across, TILE, TILE, 3)
               .swapaxes(1, 2)
               .reshape(424, 640, 3))
    return picture.clip(0, 255).astype(np.uint8)

if __name__ == "__main__":
    print("Tiles:", tiles.shape[0],
          " Numbers per tile:", tiles.shape[1])
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.2))
    axes[0, 0].imshow(photo)
    axes[0, 0].set_title("Original")
    for box, pieces in zip(axes.flat[1:], [30, 8, 2]):
        pca = PCA(n_components=pieces, random_state=0)
        small = pca.fit_transform(tiles)
        # Count everything we'd have to save
        saved = small.size + pca.components_.size + 192
        share = saved / tiles.size
        kept = pca.explained_variance_ratio_.sum()
        print(f"{pieces:2} pieces: {kept:.1%} of the information"
              f" in {share:.1%} of the numbers")
        box.imshow(rebuild(pca.inverse_transform(small)))
        box.set_title(f"{pieces} pieces per tile")
    for box in axes.flat:
        box.axis("off")
    plt.tight_layout()
    plt.savefig("photo.png", dpi=200)
    plt.show()
