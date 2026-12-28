import math

# (grip score, braking score, what the driver uses it for)
cars = [
    (9, 9, "Track"), (8, 9, "Track"), (9, 7, "Track"),
    (3, 4, "Street"), (4, 3, "Street"), (2, 4, "Street"),
    (6, 5, "Street"),
]
mystery = (7, 7)

# 1. Measure the distance to every car
ranked = []
for grip, braking, use in cars:
    distance = math.dist(mystery, (grip, braking))
    ranked.append((distance, use))
ranked.sort()

# 2. Let the 3 closest vote
closest = ranked[:3]
for distance, use in closest:
    print(f"{use:6} {distance:.1f} away")
votes = [use for _, use in closest]
print("Answer:", max(set(votes), key=votes.count))
