from sklearn.ensemble import IsolationForest

from check_answers import fraud
from fraud import charges

for clues in [["dollars"], ["hour"], ["miles_from_home"],
              ["dollars", "hour", "miles_from_home"]]:
    model = IsolationForest(contamination=0.02, random_state=0)
    flagged = model.fit_predict(charges[clues]) == -1
    print(f"caught {(flagged & fraud).sum():2} of 15 "
          f"using {', '.join(clues)}")
