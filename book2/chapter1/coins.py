import pandas as pd

# A handful of coins. Nobody told us what they are.
coins = pd.DataFrame({
    "width_mm": [18, 27, 19, 26, 18, 27, 40, 19, 26],
    "grams":    [2.3, 8.1, 2.5, 7.9, 2.4, 8.0, 3.0, 2.4, 8.2],
})
print(coins.sort_values("width_mm").to_string(index=False))
