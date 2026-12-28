import matplotlib.pyplot as plt

from herds import by_dbscan, by_kmeans, pings

fig, axes = plt.subplots(1, 2, figsize=(10, 4.8))
for box, groups, title in [
    (axes[0], by_kmeans, "K-Means"),
    (axes[1], by_dbscan, "DBSCAN"),
]:
    for group, marker, color in [(0, "o", "tab:blue"),
                                 (1, "s", "tab:orange"),
                                 (-1, "x", "black")]:
        part = pings[groups == group]
        if len(part) > 0:
            name = "Noise" if group == -1 else f"Group {group}"
            box.scatter(part["miles_east"], part["miles_north"],
                        marker=marker, color=color, s=24,
                        label=name)
    box.set_title(title)
    box.set_xlabel("Miles east")
    box.set_ylabel("Miles north")
    box.set_ylim(0, 21)
    box.legend(loc="upper center", ncols=3, fontsize=8)
plt.tight_layout()
plt.savefig("herds.png", dpi=200)
plt.show()
