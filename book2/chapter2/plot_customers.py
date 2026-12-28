import matplotlib.pyplot as plt

from customer_groups import customers, model, scaler

for group, marker in enumerate(["o", "s", "^"]):
    part = customers[customers["group"] == group]
    plt.scatter(part["visits_per_year"],
                part["dollars_per_visit"],
                marker=marker, s=22, label=f"Group {group}")

pins = scaler.inverse_transform(model.cluster_centers_)
plt.scatter(pins[:, 0], pins[:, 1], marker="X", s=200,
            color="black", label="Pins")
plt.xlabel("Visits per year")
plt.ylabel("Dollars per visit")
plt.title("Three kinds of customer")
plt.legend()
plt.savefig("customers.png", dpi=200)
plt.show()
