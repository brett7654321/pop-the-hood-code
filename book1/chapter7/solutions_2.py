from sklearn.model_selection import cross_val_predict

from costs import best_cutoff, cost_per_car
from scoreboard import X, racers, y

for dropped in [None] + list(X.columns):
    columns = [c for c in X.columns if c != dropped]
    risk = cross_val_predict(
        racers["Logistic regression"], X[columns], y, cv=5,
        method="predict_proba"
    )[:, 1]
    cost = cost_per_car(y, risk, best_cutoff(y, risk))
    print(f"Without {str(dropped):15} ${cost:,.0f} per car")
