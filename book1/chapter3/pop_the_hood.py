import math

from part_failure import model

miles_dial, temp_dial = model.coef_[0]
start = model.intercept_[0]

print()
print(f"Miles dial:  {miles_dial:+.3f}")
print(f"Temp dial:   {temp_dial:+.3f}")
print(f"Start:       {start:+.1f}")

# Work out the middle pump by hand: 95,000 miles, 212 degrees
score = miles_dial * 95 + temp_dial * 212 + start
risk = 1 / (1 + math.exp(-score))
print(f"Score {score:.2f} -> risk {risk * 100:.0f}%")
