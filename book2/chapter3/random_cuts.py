import random

random.seed(1)
prices = [22, 24, 25, 26, 27, 28, 29, 31, 33, 95]

def cuts_to_isolate(target):
    """Cut at random until the target is all alone."""
    group = prices
    cuts = 0
    while len(group) > 1:
        cut = random.uniform(min(group), max(group))
        if target <= cut:
            group = [p for p in group if p <= cut]
        else:
            group = [p for p in group if p > cut]
        cuts += 1
    return cuts

for target in [27, 95]:
    tries = [cuts_to_isolate(target) for _ in range(1000)]
    print(f"${target}: {sum(tries) / 1000:.1f} cuts on average")
