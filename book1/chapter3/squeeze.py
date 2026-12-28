import math

def squeeze(score):
    """Turn any score into a number between 0 and 1."""
    return 1 / (1 + math.exp(-score))

for score in [-10, -2, 0, 2, 10]:
    print(f"score {score:3} -> {squeeze(score) * 100:5.1f}%")
