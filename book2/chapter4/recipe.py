import matplotlib.pyplot as plt

from squeeze_digits import X, squeeze

pca, small, rebuilt = squeeze(10)
print("Digit 0 as 64 pixels, now 10 numbers:")
print(small[0].round(1))

# Rebuild it by hand: the average, plus some of each piece
by_hand = pca.mean_.copy()
for amount, piece in zip(small[0], pca.components_):
    by_hand += amount * piece
print("Same as scikit-learn's rebuild:",
      abs(by_hand - rebuilt[0]).max() < 0.001)

fig, axes = plt.subplots(1, 6, figsize=(9, 2))
axes[0].imshow(pca.mean_.reshape(8, 8), cmap="gray_r")
axes[0].set_title("Average")
for number, box in enumerate(axes[1:]):
    piece = pca.components_[number].reshape(8, 8)
    box.imshow(piece, cmap="gray_r", vmin=-0.4, vmax=0.4)
    box.set_title(f"Piece {number + 1}")
for box in axes:
    box.axis("off")
plt.tight_layout()
plt.savefig("pieces.png", dpi=200)
plt.show()
