import random

import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

random.seed(12)
rows = []
for _ in range(300):
    age = random.randint(1, 25)
    rows.append([age, round(age * random.uniform(3000, 16000)),
                 random.randrange(100, 501, 5)])
lot = pd.DataFrame(rows, columns=["age", "miles", "horsepower"])

for name, table in [("Raw units", lot.values),
                    ("Scaled", StandardScaler()
                     .fit_transform(lot))]:
    pca = PCA(n_components=1).fit(table)
    recipe = [f"{part:.2f}" for part in abs(pca.components_[0])]
    kept = pca.explained_variance_ratio_[0]
    print(f"{name}: keeps {kept:.0%}")
    print("  age, miles, horsepower =", ", ".join(recipe))
