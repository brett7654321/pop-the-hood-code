import pandas as pd
from sklearn.cluster import DBSCAN, KMeans

pings = pd.read_csv("pings.csv")

# Both columns are in miles, so there's no need to scale
kmeans = KMeans(n_clusters=2, n_init=10, random_state=0)
by_kmeans = pd.Series(kmeans.fit_predict(pings))

# Reach: 1.5 miles. Crowd: 5 pings.
dbscan = DBSCAN(eps=1.5, min_samples=5)
by_dbscan = pd.Series(dbscan.fit_predict(pings))

if __name__ == "__main__":
    print("K-Means groups:")
    print(by_kmeans.value_counts().sort_index().to_string())
    print("DBSCAN groups:")
    print(by_dbscan.value_counts().sort_index().to_string())
    print("\nPings that DBSCAN left out:")
    print(pings[by_dbscan == -1].to_string(index=False))
