import pandas as pd

homes = pd.DataFrame({
    "bedrooms": [2, 3, 4, 3, 5],
    "square_feet": [900, 1400, 2300, 1600, 3100],
    "lot_acres": [0.1, 0.2, 0.5, 0.3, 1.2],
    "price": [180000, 260000, 410000, 295000, 640000],
})
spread = homes.max() - homes.min()
print(spread.sort_values(ascending=False).to_string())
