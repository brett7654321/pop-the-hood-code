import random

import pandas as pd
from sklearn.decomposition import PCA
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

random.seed(1)
rows, cracked = [], []
for _ in range(400):
    size = random.gauss(0, 1)
    crack = random.random() < 0.5
    # Four clues about size, and one about the crack
    row = [size + random.gauss(0, 0.1) for _ in range(4)]
    row.append(3 * crack + random.gauss(0, 0.5))
    rows.append(row)
    cracked.append(crack)
parts = pd.DataFrame(rows, columns=[
    "length", "width", "height", "weight", "ping_sound",
])
X = StandardScaler().fit_transform(parts)

model = KNeighborsClassifier(n_neighbors=5)
for pieces in [1, 2]:
    pca = PCA(n_components=pieces)
    small = pca.fit_transform(X)
    score = cross_val_score(model, small, cracked, cv=5).mean()
    kept = pca.explained_variance_ratio_.sum()
    print(f"{pieces} piece(s): kept {kept:.0%} of the "
          f"information, crack test right {score:.0%}")
