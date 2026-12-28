import pandas as pd
from sklearn.ensemble import IsolationForest

charges = pd.read_csv("charges.csv")

# Flag the strangest 2% of charges
model = IsolationForest(contamination=0.02, random_state=0)
flags = model.fit_predict(charges)        # -1 means odd
scores = model.score_samples(charges)     # lower means odder

if __name__ == "__main__":
    print("Flagged:", (flags == -1).sum(), "of", len(charges))
    print("\nThe five strangest:")
    strangest = charges.assign(score=scores.round(2))
    print(strangest.sort_values("score").head(5)
          .to_string(index=False))
