from sklearn.tree import export_text

from first_ai import X, model

print()
print(export_text(model, feature_names=list(X.columns)))
