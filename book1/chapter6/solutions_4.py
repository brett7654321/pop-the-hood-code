from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier

from engine_check import X_test, X_train, report, y_train

knobs = {
    "max_depth": [3, 5, 8, None],
    "min_samples_leaf": [1, 5, 20],
    "class_weight": [None, "balanced"],
}
search = GridSearchCV(
    DecisionTreeClassifier(random_state=0),
    knobs, cv=5, scoring="recall"
)
search.fit(X_train, y_train)

print("Combinations tried:", len(search.cv_results_["params"]))
for knob, value in search.best_params_.items():
    print(f"  {knob} = {value}")

report(search.predict(X_test))
