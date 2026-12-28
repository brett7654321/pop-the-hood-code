from sklearn.ensemble import GradientBoostingClassifier

from animal_tree import X_test, X_train, y_test, y_train

def score_without(dropped):
    model = GradientBoostingClassifier(random_state=0)
    # Drop the clues from BOTH piles
    model.fit(X_train.drop(columns=dropped), y_train)
    return model.score(X_test.drop(columns=dropped), y_test)

for dropped in [[], ["feathers"], ["cold_blooded"],
                ["feathers", "cold_blooded"]]:
    score = score_without(dropped)
    print(f"{score * 100:.0f}%  without {dropped}")
