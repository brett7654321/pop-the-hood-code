from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

from battery import healthy, live

scaler = StandardScaler()
X = scaler.fit_transform(healthy)
finder = NearestNeighbors(n_neighbors=5).fit(X)

def loneliness(readings):
    """Average distance to the 5 closest healthy readings."""
    gaps, _ = finder.kneighbors(scaler.transform(readings))
    return gaps.mean(axis=1)

# Allow a bit more than the loneliest healthy reading
limit = loneliness(healthy).max() * 1.5

if __name__ == "__main__":
    print(f"Alarm limit: {limit:.2f}")
    for time, score in zip(live.index, loneliness(live)):
        print(f"{time}  loneliness {score:5.2f} ",
              "ALARM" if score > limit else "ok")
