from sklearn.model_selection import KFold, cross_val_score

from lucky_split import X, tree, y

folds = KFold(n_splits=5, shuffle=True, random_state=0)
scores = cross_val_score(tree, X, y, cv=folds)

print()
print("Five exams:", [f"{s:.0%}" for s in scores])
print(f"Average:    {scores.mean():.0%}")
