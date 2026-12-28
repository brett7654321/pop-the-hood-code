from brain import SmartCar
from school import school, test_laps
from track import TRACK
from tracks import NEW_TRACKS

tracks = [TRACK, *NEW_TRACKS.values()]
for memory in [100, 1000, 20000]:
    home = new = 0
    for seed in range(4):
        brain = school(seed=seed, memory=memory)
        news, _ = test_laps(brain, SmartCar, tracks)
        home += news[0] == "finished"
        new += news[1:].count("finished")
    print(f"Remembers {memory:6,}: practice track {home} of 4, "
          f"new tracks {new} of 16")
