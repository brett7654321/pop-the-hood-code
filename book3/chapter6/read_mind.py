import keras
import matplotlib.pyplot as plt
import numpy as np
import driver
from matplotlib.colors import ListedColormap

brain = keras.models.load_model("driver_0.keras")
table = driver.practice(seed=0)
names = ["left", "straight", "right"]

# Every mix of left and right eyes, with a wall 3 squares ahead
steps = np.linspace(0.25, 8, 120)
left, right = np.meshgrid(steps, steps)
ahead = np.full_like(left, 3)
views = np.stack([left, ahead, right], axis=-1).reshape(-1, 3)

network = brain.predict(views / 8, batch_size=1000,
                        verbose=0).argmax(axis=1)
notebook = [names.index(driver.best_move(
    table, tuple(min(3, int(d / 1.5)) for d in view)))
    for view in views]

fig, boxes = plt.subplots(1, 2, figsize=(9, 4))
colors = ListedColormap(["#4c78a8", "#dddddd", "#f58518"])
for box, choice, title in zip(boxes, [notebook, network],
                              ["Notebook", "Network"]):
    box.imshow(np.reshape(choice, left.shape), origin="lower",
               extent=(0, 8, 0, 8), cmap=colors, vmin=0, vmax=2)
    box.set_title(title)
    box.set_xlabel("Open road on the left")
    box.set_ylabel("Open road on the right")
for color, name in zip(colors.colors, names):
    boxes[1].plot([], [], "s", color=color, label=name)
boxes[1].legend(loc="upper left", bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.savefig("mind.png", dpi=200)
plt.show()
