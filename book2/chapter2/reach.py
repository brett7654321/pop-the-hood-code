from sklearn.cluster import DBSCAN

from herds import pings

for reach in [0.3, 0.6, 1.5, 2.5, 4.0, 6.0]:
    groups = DBSCAN(eps=reach, min_samples=5).fit_predict(pings)
    herds = len(set(groups) - {-1})
    noise = list(groups).count(-1)
    print(f"Reach {reach} miles: herds {herds:2}, "
          f"pings left out {noise:3}")
