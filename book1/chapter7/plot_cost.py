import matplotlib.pyplot as plt
from sklearn.model_selection import cross_val_predict

from costs import best_cutoff, cost_per_car
from scoreboard import X, racers, y

risk = cross_val_predict(
    racers["Logistic regression"], X, y, cv=5,
    method="predict_proba"
)[:, 1]
cutoffs = [c / 100 for c in range(1, 100)]
costs = [cost_per_car(y, risk, c) for c in cutoffs]
best = best_cutoff(y, risk)

plt.plot(cutoffs, costs)
plt.axvline(best, linestyle="--", color="gray",
            label=f"Cheapest cutoff: {best:.0%}")
plt.axvline(0.5, linestyle=":", color="black",
            label="Usual cutoff: 50%")
plt.xlabel("Walk away when the lemon risk is above...")
plt.ylabel("Average cost of mistakes per car ($)")
plt.title("What our mistakes cost")
plt.legend()
plt.savefig("cost.png", dpi=200)
plt.show()
