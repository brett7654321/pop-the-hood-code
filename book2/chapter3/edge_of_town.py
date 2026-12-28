import pandas as pd

from battery import healthy, monitor

print("Lowest healthy voltage:", healthy["volts"].min())
tests = pd.DataFrame({
    "amps": [30.0] * 5,
    "volts": [24.5, 22.0, 19.4, 10.0, 0.0],
    "temp_f": [75.0] * 5,
})
for volts, score in zip(tests["volts"],
                        monitor.score_samples(tests)):
    print(f"{volts:4} V: score {score:.3f}")
