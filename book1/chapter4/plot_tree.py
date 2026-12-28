import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

from animal_tree import clues, small

plt.figure(figsize=(12, 5))
plot_tree(small, feature_names=clues,
          class_names=list(small.classes_),
          impurity=False, fontsize=10)
plt.savefig("tree.png", dpi=200, bbox_inches="tight")
plt.show()
