from sklearn.model_selection import cross_val_predict
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from costs import best_cutoff, cost_per_car
from scoreboard import X, y

neighbors = KNeighborsClassifier(n_neighbors=15)
for name, model in [
    ("Raw units", neighbors),
    ("Same scale", make_pipeline(StandardScaler(), neighbors)),
]:
    risk = cross_val_predict(
        model, X, y, cv=5, method="predict_proba"
    )[:, 1]
    cost = cost_per_car(y, risk, best_cutoff(y, risk))
    print(f"{name:10} ${cost:,.0f} per car")
