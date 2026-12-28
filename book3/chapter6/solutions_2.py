from brain import SmartCar, new_brain
from school import school, test_laps
from track import TRACK

for width in [2, 4, 8, 32]:
    finished = 0
    for seed in range(3):
        brain = school(seed=seed, width=width)
        news, _ = test_laps(brain, SmartCar, [TRACK])
        finished += news[0] == "finished"
    dials = new_brain(width=width).count_params()
    print(f"{dials:5} dials: {finished} of 3 finish")
