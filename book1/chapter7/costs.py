BAD_BUY = 4000    # we bought a lemon
LOST_DEAL = 800   # we walked away from a good car

def cost_per_car(lemon, risk, cutoff):
    """Average cost of our mistakes at this cutoff."""
    walk_away = risk >= cutoff
    bad_buys = ((lemon == 1) & ~walk_away).sum()
    lost_deals = ((lemon == 0) & walk_away).sum()
    total = bad_buys * BAD_BUY + lost_deals * LOST_DEAL
    return total / len(lemon)

def best_cutoff(lemon, risk):
    """Try cutoffs from 5% to 95% and keep the cheapest."""
    cutoffs = [c / 100 for c in range(5, 100, 5)]
    return min(cutoffs,
               key=lambda c: cost_per_car(lemon, risk, c))
