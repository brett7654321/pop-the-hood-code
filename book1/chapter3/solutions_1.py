import pandas as pd

from part_failure import model

pumps = pd.DataFrame({
    "thousand_miles": [120, 120, 120],
    "temp_f": [190, 210, 230],
})
print()
for risk in model.predict_proba(pumps)[:, 1]:
    print(f"{risk * 100:.0f}%")
