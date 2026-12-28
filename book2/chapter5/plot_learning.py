import matplotlib.pyplot as plt
import numpy as np

from learner import train

# Average 30 explorers, because any one of them is jumpy
runs = [train(tries=100, seed=s)[1] for s in range(30)]
average = np.mean(runs, axis=0)

plt.plot(range(1, 101), average)
plt.axhline(13, linestyle="--", color="gray",
            label="Shortest route (13 steps)")
plt.xlabel("Try number")
plt.ylabel("Steps to finish or crash")
plt.title("Learning the maze")
plt.ylim(0)
plt.legend()
plt.savefig("learning.png", dpi=200)
plt.show()
