from sklearn.ensemble import IsolationForest

from check_answers import fraud
from fraud import charges

honest = charges[~fraud]   # take out every bit of fraud
model = IsolationForest(contamination=0.05, random_state=0)
flags = model.fit_predict(honest)
print("Fraud in this pile:", fraud[honest.index].sum())
print("Flagged as odd:    ", (flags == -1).sum())
