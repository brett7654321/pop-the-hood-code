# Gallons in the tank, and how far each car went
gallons = [1, 2, 3, 4]
miles = [30, 60, 90, 120]

def loss(dial):
    """Average squared miss. Smaller is better."""
    total = 0
    for g, m in zip(gallons, miles):
        total += (g * dial - m) ** 2
    return total / len(miles)

dial = 5.0      # a bad starting guess
for attempt in range(1, 31):
    # Which way is downhill? Test a tiny turn of the dial.
    slope = (loss(dial + 0.001) - loss(dial)) / 0.001
    dial -= 0.02 * slope
    if attempt in [1, 2, 3, 5, 10, 30]:
        print(f"Try {attempt:2}: dial {dial:5.2f}, "
              f"loss {loss(dial):7.2f}")
