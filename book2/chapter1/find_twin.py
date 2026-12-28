import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

lot = pd.read_csv("lot.csv")
clues = ["age_years", "miles", "horsepower"]
X = lot[clues]
wanted = pd.DataFrame({
    "age_years": [5], "miles": [60000], "horsepower": [300],
})

# 1. RAW UNITS: miles is the bully
raw = NearestNeighbors(n_neighbors=3).fit(X)
_, raw_rows = raw.kneighbors(wanted)

# 2. SCALE FIRST, then search
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)      # learn and apply
wanted_scaled = scaler.transform(wanted)  # apply only
fair = NearestNeighbors(n_neighbors=3).fit(X_scaled)
_, fair_rows = fair.kneighbors(wanted_scaled)

if __name__ == "__main__":
    print("Wanted: 5 years, 60,000 miles, 300 horsepower")
    print("\nClosest in raw units:")
    print(lot.iloc[raw_rows[0]].to_string(index=False))
    print("\nClosest after scaling:")
    print(lot.iloc[fair_rows[0]].to_string(index=False))
