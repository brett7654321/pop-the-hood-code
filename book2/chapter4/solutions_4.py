import numpy as np
from sklearn.decomposition import PCA

from squeeze_digits import X

pca = PCA(n_components=20, random_state=0).fit(X[:1500])

def surprise(pictures):
    """How badly does the rebuilt picture miss?"""
    rebuilt = pca.inverse_transform(pca.transform(pictures))
    return abs(rebuilt - pictures).mean(axis=1)

new_digits = X[1500:]
letter_x = np.where(np.eye(8) + np.eye(8)[::-1] > 0, 16, 0)
stripes = np.tile([[16], [0]], (4, 8))
static = np.random.default_rng(0).integers(0, 17, (8, 8))

print(f"New digits, typical: {surprise(new_digits).mean():.1f}")
print(f"New digits, worst:   {surprise(new_digits).max():.1f}")
for name, picture in [("Letter X", letter_x),
                      ("Stripes", stripes), ("Static", static)]:
    score = surprise(picture.reshape(1, 64))[0]
    print(f"{name + ':':20} {score:.1f}")
