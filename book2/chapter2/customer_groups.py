import pandas as pd
from sklearn.cluster import KMeans

from elbow import X, customers, scaler

model = KMeans(n_clusters=3, n_init=10, random_state=0)
customers["group"] = model.fit_predict(X)

if __name__ == "__main__":
    # Turn the pins back into visits and dollars
    pins = scaler.inverse_transform(model.cluster_centers_)
    sizes = customers["group"].value_counts()
    for group, (visits, dollars) in enumerate(pins):
        print(f"Group {group}: {sizes[group]:3} customers, "
              f"{visits:4.1f} visits a year, "
              f"${dollars:.0f} a visit")

    # Which group does a new customer belong to?
    new = pd.DataFrame({
        "visits_per_year": [12], "dollars_per_visit": [85],
    })
    print("New customer: group",
          model.predict(scaler.transform(new))[0])
