import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

from find_twin import clues, lot, wanted

def closest_three(columns):
    scaler = StandardScaler()
    X = scaler.fit_transform(lot[columns])
    finder = NearestNeighbors(n_neighbors=3).fit(X)
    target_scaled = scaler.transform(target[columns])
    _, rows = finder.kneighbors(target_scaled)
    return lot.iloc[rows[0]].to_string(index=False)

target = wanted.copy()
target["car"] = 301   # just the next number on the list

print("Good clues only:")
print(closest_three(clues))
print("\nWith the car number added:")
print(closest_three(clues + ["car"]))
