import matplotlib.pyplot as plt

from find_twin import X, X_scaled

fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4.5))

left.scatter(X["age_years"], X["miles"], s=12)
left.set_xlim(-200000, 200000)   # same scale both ways
left.set_ylim(0, 400000)
left.set_xticks([-200000, 0, 200000])
left.set_title("Raw: what the computer sees")
left.set_xlabel("Age (years)")
left.set_ylabel("Miles")

right.scatter(X_scaled[:, 0], X_scaled[:, 1], s=12)
right.set_xlim(-3.5, 3.5)
right.set_ylim(-3.5, 3.5)
right.set_title("Scaled: both clues count")
right.set_xlabel("Age (scaled)")
right.set_ylabel("Miles (scaled)")

plt.tight_layout()
plt.savefig("scaling.png", dpi=200)
plt.show()
