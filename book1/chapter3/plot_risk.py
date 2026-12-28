import matplotlib.pyplot as plt
import pandas as pd

from part_failure import model, parts

miles = pd.DataFrame({"thousand_miles": range(0, 201)})
plt.scatter(parts["thousand_miles"], parts["failed"],
            alpha=0.25, color="black", label="Pumps on file")

for temp, style in [(190, ":"), (210, "-"), (230, "--")]:
    miles["temp_f"] = temp
    risk = model.predict_proba(miles)[:, 1]
    plt.plot(miles["thousand_miles"], risk,
             linestyle=style, label=f"Running at {temp} F")

plt.xlabel("Thousands of miles")
plt.ylabel("Chance of failure (0 to 1)")
plt.title("Water pump risk")
plt.legend(loc="lower right", bbox_to_anchor=(1, 0.06))
plt.savefig("risk.png", dpi=200)
plt.show()
