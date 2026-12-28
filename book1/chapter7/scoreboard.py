from sklearn.ensemble import (
    GradientBoostingClassifier,
    RandomForestClassifier,
)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

from costs import BAD_BUY, best_cutoff, cost_per_car
from prepare import clues, study

X, y = study[clues], study["lemon"]
racers = {
    "Logistic regression": LogisticRegression(max_iter=5000),
    "Naive Bayes": GaussianNB(),
    "Small tree": DecisionTreeClassifier(
        max_depth=4, random_state=0),
    "Random forest": RandomForestClassifier(
        n_estimators=200, min_samples_leaf=5, random_state=0),
    "Boosting": GradientBoostingClassifier(random_state=0),
    "15 neighbors": KNeighborsClassifier(n_neighbors=15),
}

if __name__ == "__main__":
    print("Model                Accuracy  Cutoff  Cost per car")
    print(f"{'Buy everything':20} {(y == 0).mean():7.0%}"
          f"       -  ${y.mean() * BAD_BUY:,.0f}")
    for name, model in racers.items():
        # Five folds: each car is judged by a model
        # that never studied it
        risk = cross_val_predict(
            model, X, y, cv=5, method="predict_proba"
        )[:, 1]
        cutoff = best_cutoff(y, risk)
        accuracy = ((risk >= 0.5) == y).mean()
        print(f"{name:20} {accuracy:7.0%} {cutoff:7.0%}"
              f"  ${cost_per_car(y, risk, cutoff):,.0f}")
