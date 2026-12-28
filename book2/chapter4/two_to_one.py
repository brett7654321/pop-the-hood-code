import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

cars = pd.DataFrame({
    "length_in":  [160, 170, 180, 190, 200, 225],
    "weight_lbs": [2300, 2800, 3200, 3700, 4300, 5600],
}, index=["city car", "hatchback", "coupe", "sedan",
          "SUV", "pickup"])
X = StandardScaler().fit_transform(cars)

# By hand: average the two scaled clues into one "size" score
by_hand = X.mean(axis=1)

# Let PCA squeeze 2 columns into 1
pca = PCA(n_components=1)
squeezed = pca.fit_transform(X)[:, 0]

print("              By hand    PCA")
for name, mine, theirs in zip(cars.index, by_hand, squeezed):
    print(f"{name:12} {mine:8.2f} {theirs:6.2f}")
kept = pca.explained_variance_ratio_.sum()
print(f"Information kept: {kept:.1%}")
