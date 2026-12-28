from stopping_distance import X, y, model

def average_squared_miss(slope, intercept):
    guesses = slope * X["speed_mph"] + intercept
    misses = y - guesses
    return (misses ** 2).mean()

print()
for slope in [3, 4, 4.92, 6, 7]:
    # Use the best starting point for each slope
    intercept = y.mean() - slope * X["speed_mph"].mean()
    score = average_squared_miss(slope, intercept)
    print(f"Slope {slope:<4} -> penalty {score:6.0f}")
