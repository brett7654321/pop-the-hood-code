import pandas as pd

from neighbor_monitor import limit, loneliness

# Same load every day, but the battery is slowly wearing out
for day in range(0, 101):
    reading = pd.DataFrame({
        "amps": [30.0], "volts": [24.5 - 0.03 * day],
        "temp_f": [74.5],
    })
    score = loneliness(reading)[0]
    if day % 10 == 0 or score > limit:
        print(f"Day {day:2}: {reading['volts'][0]:.2f} V, "
              f"loneliness {score:.2f}")
    if score > limit:
        print("ALARM")
        break
