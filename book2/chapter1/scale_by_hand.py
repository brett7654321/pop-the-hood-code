import pandas as pd
from sklearn.preprocessing import StandardScaler

ages = pd.DataFrame({"age_years": [2, 4, 6, 8, 10]})

average = ages["age_years"].mean()
spread = ages["age_years"].std(ddof=0)
print(f"Average: {average}, spread: {spread:.2f}")

by_hand = (ages["age_years"] - average) / spread
print("By hand:     ", by_hand.round(2).tolist())

scaler = StandardScaler()
scaled = scaler.fit_transform(ages)
print("scikit-learn:", scaled[:, 0].round(2).tolist())
