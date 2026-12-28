import random

from sklearn.cluster import KMeans

random.seed(0)
# 300 dots scattered at random. There are no groups here.
dots = [[random.random(), random.random()] for _ in range(300)]

model = KMeans(n_clusters=4, n_init=10, random_state=0)
groups = list(model.fit_predict(dots))
for group in range(4):
    print(f"Group {group}: {groups.count(group)} dots")
