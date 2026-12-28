from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

digits = load_digits()
X = digits.data          # 1,797 digits, 64 pixels each

def squeeze(pieces):
    """Squeeze every digit, then rebuild it."""
    pca = PCA(n_components=pieces, random_state=0)
    small = pca.fit_transform(X)
    rebuilt = pca.inverse_transform(small)
    return pca, small, rebuilt

if __name__ == "__main__":
    print("Pieces  Info kept  Pixels off by")
    for pieces in [1, 2, 5, 10, 20, 40, 64]:
        pca, small, rebuilt = squeeze(pieces)
        kept = pca.explained_variance_ratio_.sum()
        miss = abs(rebuilt - X).mean()
        print(f"{pieces:6} {kept:10.0%} {miss:10.1f}")
