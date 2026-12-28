from sklearn.neighbors import NearestNeighbors

movies = ["Space Chase", "Desert Duel", "Robot Heist",
          "Paris in June", "The Last Letter"]
fans = {               # ratings from 1 to 5
    "Ana":   [5, 4, 5, 1, 2],
    "Ben":   [1, 2, 1, 5, 4],
    "Chloe": [4, 5, 4, 2, 1],
    "Dev":   [2, 1, 2, 4, 5],
}
# You have seen only the first and fourth movies
seen = [0, 3]
you = [5, 1]

names = list(fans)
ratings = [[fans[name][i] for i in seen] for name in names]
finder = NearestNeighbors(n_neighbors=1).fit(ratings)
_, closest = finder.kneighbors([you])
twin = names[closest[0][0]]
print("Your movie twin:", twin)

unseen = [i for i in range(len(movies)) if i not in seen]
best = max(unseen, key=lambda i: fans[twin][i])
print("Watch next:", movies[best])
