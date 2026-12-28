import keras
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from first_net import make_network
from straight_line import X_train, scaler, tires, y_train

# Every mix of temperature and pressure, as one long list
temps, psis = np.meshgrid(np.linspace(120, 260, 60),
                          np.linspace(24, 40, 60))
grid = scaler.transform(pd.DataFrame({
    "temp_f": temps.ravel(), "psi": psis.ravel(),
}))

keras.utils.set_random_seed(0)
model = make_network()
done = 0
fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for box, epochs in zip(axes, [5, 15, 60]):
    model.fit(X_train, y_train, epochs=epochs - done, verbose=0)
    done = epochs
    chance = model.predict(grid, verbose=0).reshape(60, 60)
    box.contourf(temps, psis, chance, levels=[0, 0.5, 1],
                 colors=["white", "lightskyblue"])
    for grip, marker, color in [(0, "x", "gray"),
                                (1, "o", "black")]:
        part = tires[tires["grip"] == grip][:120]
        box.scatter(part["temp_f"], part["psi"], s=14,
                    marker=marker, color=color, linewidths=1)
    box.set_title(f"After {epochs} epochs")
    box.set_xticks([140, 180, 220])
    box.set_xlabel("Tire temperature (F)")
axes[0].set_ylabel("Pressure (psi)")
plt.tight_layout()
plt.savefig("learning.png", dpi=200)
plt.show()
