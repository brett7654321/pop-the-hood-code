import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

customers = pd.read_csv("customers.csv")
scaler = StandardScaler()
X = scaler.fit_transform(customers)

if __name__ == "__main__":
    for k in range(1, 8):
        model = KMeans(n_clusters=k, n_init=10, random_state=0)
        model.fit(X)
        bar = "#" * round(model.inertia_ / 10)
        print(f"K = {k}: {model.inertia_:5.0f} {bar}")
