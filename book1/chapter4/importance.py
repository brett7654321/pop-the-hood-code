import pandas as pd

from race_forest import X, forest

shares = pd.Series(forest.feature_importances_, index=X.columns)
for clue, share in shares.sort_values(ascending=False).items():
    print(f"{clue:15} {share * 100:4.1f}%")
