from sklearn.decomposition import PCA

from squeeze_digits import X

for share in [0.50, 0.80, 0.90, 0.95, 0.99]:
    pca = PCA(n_components=share).fit(X)
    print(f"To keep {share:.0%}: {pca.n_components_} pieces")
