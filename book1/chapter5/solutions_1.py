import math

cars = [
    (9, 9, "Track"), (8, 9, "Track"), (9, 7, "Track"),
    (3, 4, "Street"), (4, 3, "Street"), (2, 4, "Street"),
    (6, 5, "Street"),
]
mystery = (7, 6)
ranked = sorted((math.dist(mystery, (grip, braking)), use)
                for grip, braking, use in cars)

for k in [1, 3]:
    votes = [use for _, use in ranked[:k]]
    print(f"K = {k}: {max(set(votes), key=votes.count)}")
