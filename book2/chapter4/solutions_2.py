import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

drivers = pd.DataFrame({
    "corner_speed": [9, 8, 3, 2, 8, 3, 9, 2],
    "braking":      [8, 9, 2, 3, 9, 2, 8, 3],
    "launch":       [2, 9, 8, 2, 3, 9, 8, 3],
    "top_speed":    [3, 8, 9, 3, 2, 8, 9, 2],
}, index=["Ana", "Ben", "Cruz", "Dee", "Eli", "Fay",
          "Gus", "Hana"])
X = StandardScaler().fit_transform(drivers)
pca = PCA(n_components=2)
small = pca.fit_transform(X)

recipe = pd.DataFrame(abs(pca.components_).round(2),
                      columns=drivers.columns,
                      index=["Piece 1", "Piece 2"])
print(recipe.to_string())
print(f"Kept: {pca.explained_variance_ratio_.sum():.0%}")
for name, (one, two) in zip(drivers.index, small):
    print(f"{name:5} {one:+.1f} {two:+.1f}")
