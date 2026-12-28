import pandas as pd
from sklearn.ensemble import IsolationForest

from fraud import charges

fraud = pd.read_csv("answers.csv")["fraud"] == 1

if __name__ == "__main__":
    print("Real fraud:", fraud.sum())
    for rate in [0.005, 0.01, 0.02, 0.05, 0.10]:
        model = IsolationForest(
            contamination=rate, random_state=0
        )
        flagged = model.fit_predict(charges) == -1
        caught = (flagged & fraud).sum()
        print(f"Flag {rate:5.1%}: caught {caught:2}, "
              f"missed {fraud.sum() - caught:2}, "
              f"false alarms {(flagged & ~fraud).sum():2}")
