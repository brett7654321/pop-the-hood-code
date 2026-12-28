from find_twin import X, X_scaled, clues, scaler

print("What the scaler learned:")
for clue, average, spread in zip(
    clues, scaler.mean_, scaler.scale_
):
    print(f"  {clue:10} average {average:8,.0f}"
          f"  spread {spread:7,.0f}")

def shares(table):
    """What percent of the distance comes from each clue?"""
    spreads = table.var(axis=0)
    return spreads / spreads.sum() * 100

print("\nShare of the distance   Raw   Scaled")
for clue, raw, fair in zip(
    clues, shares(X.values), shares(X_scaled)
):
    print(f"  {clue:18} {raw:6.1f}% {fair:7.1f}%")
