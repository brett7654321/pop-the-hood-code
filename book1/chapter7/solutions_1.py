from sklearn.model_selection import cross_val_predict

import costs
from scoreboard import X, racers, y

risk = cross_val_predict(
    racers["Logistic regression"], X, y, cv=5,
    method="predict_proba"
)[:, 1]
for lost_deal in [200, 800, 2000, 4000]:
    costs.LOST_DEAL = lost_deal
    cutoff = costs.best_cutoff(y, risk)
    walked = (risk >= cutoff).mean()
    print(f"Lost deal costs ${lost_deal:,}: cutoff {cutoff:.0%},"
          f" walk away from {walked:.0%}")
