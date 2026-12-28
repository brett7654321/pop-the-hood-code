from sklearn.cluster import KMeans

from elbow import X, scaler

for k in [2, 5]:
    model = KMeans(n_clusters=k, n_init=10, random_state=0)
    groups = list(model.fit_predict(X))
    pins = scaler.inverse_transform(model.cluster_centers_)
    print(f"K = {k}")
    for group, (visits, dollars) in enumerate(pins):
        print(f"  {groups.count(group):3} customers, "
              f"{visits:4.1f} visits, ${dollars:.0f} a visit")
