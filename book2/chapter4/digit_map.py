import matplotlib.pyplot as plt

from squeeze_digits import digits, squeeze

_, small, _ = squeeze(2)      # 64 numbers down to 2
plt.figure(figsize=(7, 6))
for digit in range(10):
    group = small[digits.target == digit]
    plt.scatter(group[:, 0], group[:, 1], s=8, alpha=0.4)
    # Write the digit in the middle of its group
    plt.text(group[:, 0].mean(), group[:, 1].mean(), str(digit),
             fontsize=18, weight="bold", ha="center",
             va="center")
plt.xlabel("Piece 1")
plt.ylabel("Piece 2")
plt.title("1,797 handwritten digits on one map")
plt.savefig("map.png", dpi=200)
plt.show()
