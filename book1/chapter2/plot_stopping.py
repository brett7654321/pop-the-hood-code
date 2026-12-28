import matplotlib.pyplot as plt
import pandas as pd

from low_speed import clues, curve, df, model

line = pd.DataFrame({"speed_mph": range(0, 76)})
line["speed_squared"] = line["speed_mph"] ** 2

plt.scatter(df["speed_mph"], df["stop_feet"],
            color="black", zorder=3, label="Measured stops")
plt.plot(line["speed_mph"], model.predict(line[["speed_mph"]]),
         linestyle="--", label="Straight line")
plt.plot(line["speed_mph"], curve.predict(line[clues]),
         label="With speed squared")
plt.axhline(0, color="gray", linewidth=0.8)

plt.xlabel("Speed (mph)")
plt.ylabel("Stopping distance (feet)")
plt.title("How far does it take to stop?")
plt.legend()
plt.savefig("stopping.png", dpi=200)
plt.show()
