import random

import matplotlib.pyplot as plt
import numpy as np

from draw_letters import SIZE, draw_letter

random.seed(1)
letters = [draw_letter(c, "DejaVuSansMono-Bold")
           for c in "BOOSTED"]
plate = np.hstack([x.reshape(SIZE, SIZE) for x in letters])

plt.figure(figsize=(8, 1.6))
plt.imshow(plate, cmap="gray_r")
plt.axis("off")
plt.savefig("plate.png", dpi=200, bbox_inches="tight")
plt.show()
