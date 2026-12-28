from brain import new_brain
from fast_car import FastCar

distances = 32          # each eye reads 0.25, 0.5, ... 8
speeds = 5              # 0.25, 0.5, 0.75, 1, 1.25
print(f"Situations: {distances ** 3 * speeds:,}")
print(f"Scores in the notebook: {distances ** 3 * speeds * 5:,}")
dials = new_brain(FastCar).count_params()
print(f"Dials in the brain: {dials:,}")
