from sklearn.cluster import DBSCAN, KMeans
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score

X, truth = make_moons(n_samples=200, noise=0.05, random_state=42)

kmeans = KMeans(n_clusters=2, n_init=10, random_state=0)
score = adjusted_rand_score(truth, kmeans.fit_predict(X))
print(f"K-Means:          {score:.2f}")

for reach in [0.1, 0.2, 0.3, 0.5]:
    groups = DBSCAN(eps=reach, min_samples=5).fit_predict(X)
    score = adjusted_rand_score(truth, groups)
    print(f"DBSCAN, reach {reach}: {score:.2f}")
