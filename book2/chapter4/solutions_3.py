import numpy as np
from sklearn.decomposition import PCA

from squeeze_digits import X

random = np.random.default_rng(0)
noisy = X + random.normal(0, 4, X.shape)
print(f"Noisy pictures: off by {abs(noisy - X).mean():.1f}")

for pieces in [2, 5, 10, 20, 40, 64]:
    pca = PCA(n_components=pieces, random_state=0)
    cleaned = pca.inverse_transform(pca.fit_transform(noisy))
    print(f"{pieces:2} pieces: off by "
          f"{abs(cleaned - X).mean():.1f}")
