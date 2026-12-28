import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

clean = pd.DataFrame({"miles": [20, 40, 60, 80, 100]})
typo = pd.DataFrame({"miles": [20, 40, 60, 80, 100000]})

for name, data in [("Clean", clean), ("Typo", typo)]:
    print(name)
    for scaler in [StandardScaler(), MinMaxScaler()]:
        scaled = scaler.fit_transform(data)[:, 0]
        print(f"  {type(scaler).__name__:14}",
              [f"{value:.2f}" for value in scaled])
